// ================================================================= THUMS UP (split EP30: where ₹20 of a Thums Up goes)
// First episode with a real three.js 3D layer (lib/puttu3d.js): puttu that separates into its rice/coconut layers, a kadala curry
// bowl, a ₹1 coin stack whose coins fly into each cost, and a split coconut for the twist. Facts: growth/split_27_puttu_script.md.
const D = $('defs');
const CR = JSON.parse(document.getElementById('credits').textContent);
const PH = n => 'assets/split30/' + n + '.jpg';
const RED = '#D7262E', GREEN = '#2E9E5B', ORANGE = '#F28C28', BLUE = '#4F8DF5', INK = '#14182B';

// ---------------------------------------------------------------- layers: SVG world (wall, counter) < 3D canvas < SVG overlay (titles, labels)
const STAGE = $('stage');
const CV = document.createElement('canvas'); CV.width = 1080; CV.height = 1920; Object.assign(CV.style, { position: 'absolute', left: '0', top: '0', width: '1080px', height: '1920px' }); STAGE.appendChild(CV);
const OV = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); OV.setAttribute('width', 1080); OV.setAttribute('height', 1920); OV.setAttribute('viewBox', '0 0 1080 1920'); Object.assign(OV.style, { position: 'absolute', left: '0', top: '0' }); STAGE.appendChild(OV);
const WORLD = $('world'); [...WORLD.children].filter(n => n.id === 'front' || n.id === 'flash' || (n.tagName === 'rect' && n.getAttribute('fill') === 'url(#vig)')).forEach(n => OV.appendChild(n));
const P3 = await import('./lib/thumsup3d.js');
const PW = new P3.ThumsWorld(CV);
const S3 = { campa: 0, sugar: 0, explode: 0, plateShow: 1, coinsShow: 1, coconut: 0, cocoOpen: 0, glow: 0, camA: -40, camR: 84, camH: 28, camTY: 7.5, camTX: -1, events: [] };

// ---------------------------------------------------------------- 2D labels tied to 3D anchors (in the overlay)
const LABS = $('front');
function tag(str, x, y, o = {}) { const g = el('g', {}, LABS); const ln = el('polyline', { points: '', stroke: C.navy, 'stroke-width': 4, fill: 'none' }, g); const dot = el('circle', { r: 8, fill: C.lime, stroke: C.navy, 'stroke-width': 3 }, g);
  const p = pill(g, x, y, str, Object.assign({ size: 42, bg: C.navy, fg: '#FFFFFF', anchor: o.anchor || 'start', pad: 22 }, o)); return { g, ln, dot, x, y, W: p.W || 300, anchor: o.anchor || 'start', key: o.key }; }
const TAGS = [
  Object.assign(tag('പഞ്ചസാര ₹1', 640, 1300, { bg: C.lime, fg: INK }), { key: 'rice' }),
  Object.assign(tag('കടക്കാരന് ₹3', 70, 1300), { key: 'coco' }),
  Object.assign(tag('വിതരണം · വണ്ടി ₹3', 70, 1385, { size: 38 }), { key: 'bowl' }),
  Object.assign(tag('കുപ്പി · ഗ്യാസ് · കമ്പനി ₹7', 520, 1385, { size: 34 }), { key: 'gas' })];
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
    const T = el('g', {}, $('front')); titleBar(T, 540, 296, 'ഒരു തംസ് അപ്പ്', '₹20', { bigSize: 170, gap: 144 }); T_CUR = T;
    sfx('thud', .05, .7);
    tl.set([...TAGS.map(t => t.g)], { opacity: 0 }, 0);
    tl.fromTo(S3, { camA: -40, camR: 84 }, { camA: -10, camR: 76, duration: sEnd(si) + .3, ease: 'sine.inOut', immediateRender: false }, 0);
    const tn = wAt(si, 'ഒരു', pS(si, 1)) - .25; showT(ttl('അതിലെ പഞ്ചസാരയ്ക്ക്', 'വെറും ₹1', { bigSize: 150, gap: 136 }), tn); flash(tn + .05, .25); sfx('coin', tn + .1, .6);
    const ours = front(); pill(ours, 540, 1440, 'ലേബൽ + GST നിരക്ക് · ഞങ്ങളുടെ കൂട്ടൽ · EXAMPLE · APPROX.', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 }); tl.to(ours, { opacity: 1, duration: .3 }, pS(si, 2)); tl.to(ours, { opacity: 0, duration: .3 }, sEnd(si) + .2); },
  split(si) { const t0 = sStart(si) - .2;
    showT(ttl('₹20 തംസ് അപ്പ്', 'എവിടെ പോകുന്നു?', { bigSize: 100, gap: 118 }), t0);
    tl.to(S3, { camA: 4, camR: 96, camH: 32, camTY: 8.5, camTX: .5, duration: sEnd(si) - t0, ease: 'sine.inOut' }, t0);
    tl.to(S3, { sugar: 1, duration: 1.2, ease: 'power2.out' }, wAt(si, 'ആറര', pS(si, 1)) - .2); sfx('pop', wAt(si, 'ആറര', pS(si, 1)), .5);
    const g25 = front(); pill(g25, 760, 1220, 'ലേബൽ: 26 g = 6½ കട്ട', { size: 38, bg: '#FFFFFF', fg: INK }); tl.to(g25, { opacity: 1, duration: .3 }, wAt(si, 'ഗ്രാം', pS(si, 0)) - .2); tl.to(g25, { opacity: 0, duration: .3 }, pS(si, 2) + .3);
    tl.to(S3, { explode: 1, duration: 2.0, ease: 'power2.inOut' }, pS(si, 3) - .3);
    const cue = [['rice', wAt(si, 'ഒരു', pS(si, 2)), 1, 'puttu'], ['coco', wAt(si, 'മൂന്ന്', pS(si, 3)), 3, 'off'], ['bowl', wAt(si, 'മൂന്ന്', pS(si, 4)), 3, 'off'], ['gas', wAt(si, 'ഏഴ്', pS(si, 5)), 7, 'puttu']];
    cue.forEach(([k, ta, n, to]) => { const tg = TAGS.find(x => x.key === k); tl.fromTo(tg.g, { opacity: 0 }, { opacity: 1, duration: .3, immediateRender: false }, ta - .15); S3.events.push({ t: ta - .1, n, to }); sfx('coin', ta, .5); });
    const tt = wAt(si, 'പതിനാല്', pS(si, 6)) - .2; const tot = front(); pill(tot, 540, 1475, 'ആകെ ≈ ₹14', { size: 44, bg: C.navy, fg: '#FFFFFF' }); tl.to(tot, { opacity: 1, duration: .3 }, tt); tl.to(tot, { opacity: 0, duration: .3 }, pS(si, 7) - .1);
    const tq = pS(si, 7) - .1; const q = front(); pill(q, 540, 1475, 'ബാക്കി ₹6 എവിടെ?', { size: 48, bg: RED, fg: '#FFFFFF' }); tl.to(q, { opacity: 1, duration: .3 }, tq); sfx('heartbeat', tq + .2, .4); tl.to(q, { opacity: 0, duration: .3 }, sEnd(si) + .4);
    const ex = front(); pill(ex, 540, 560, 'EXAMPLE · APPROX. · OUR CALCULATION', { size: 22, bg: '#FFFFFF', fg: '#5A6070', pad: 20 }); tl.to(ex, { opacity: 1, duration: .3 }, t0 + 1); tl.to(ex, { opacity: 0, duration: .3 }, sEnd(si) + .3); },
  twist(si) { const t0 = sStart(si) - .2; sfx('whoosh', t0, .7);
    showT(ttl('ഒരു കൗതുകം', 'ആ ₹6 = നികുതി', { bigSize: 130, gap: 128, barFill: '#FFD23F' }), t0);
    tl.to(TAGS.map(t => t.g), { opacity: 0, duration: .3 }, t0);
    tl.to(S3, { explode: 0, sugar: 0, duration: 1.0, ease: 'power2.inOut' }, t0);
    tl.to(S3, { camA: -12, camR: 74, camH: 26, camTY: 7.5, camTX: -2, duration: sEnd(si) - t0, ease: 'sine.inOut' }, t0);
    const tn = wAt(si, 'നികുതി', t0) - .1; S3.events.push({ t: tn, n: 6, to: 'off' }); tl.to(coinPill, { opacity: 0, duration: .3 }, tn + 1.2); sfx('coin', tn, .6); sfx('thud', tn + .5, .6);
    const tg = wAt(si, 'നാൽപ്പത്', pS(si, 2)) - .2; const g = front(); el('rect', { x: 290, y: 1240, width: 500, height: 180, rx: 30, fill: RED, filter: 'url(#shadow)' }, g); text(g, 540, 1300, 'തംസ് അപ്പ് GST', 34, '#FFE0E0', 'middle', { 'font-family': 'Anek' }); text(g, 540, 1385, '40%', 90, '#FFFFFF', 'middle', { 'font-weight': 900 });
    tl.fromTo(g, { opacity: 0, scale: 1.3, transformOrigin: '540px 1330px' }, { opacity: 1, scale: 1, duration: .3, ease: 'power3.out', immediateRender: false }, tg); flash(tg + .15, .2); sfx('thud', tg + .15, .7);
    const tc = wAt(si, 'ആഡംബര', pS(si, 3)) - .2; const c1 = front(); pill(c1, 300, 1475, 'ആഡംബര കാർ 40%', { size: 38, bg: C.navy, fg: '#FFFFFF' }); const c2 = front(); pill(c2, 780, 1475, 'സ്വകാര്യ വിമാനം 40%', { size: 38, bg: C.navy, fg: '#FFFFFF' });
    tl.to(c1, { opacity: 1, duration: .3 }, tc); tl.to(c2, { opacity: 1, duration: .3 }, wAt(si, 'വിമാന', tc) - .2); sfx('pop', tc + .1, .5); sfx('pop', wAt(si, 'വിമാന', tc), .5);
    const tk = wAt(si, 'കാമ്പ', pS(si, 4)) - .3; tl.to([g, c1, c2], { opacity: 0, duration: .3 }, tk - .1);
    tl.to(S3, { campa: 1, duration: .7, ease: 'back.out(1.6)' }, tk); tl.to(S3, { camA: 0, camR: 92, camH: 30, camTY: 7, camTX: 2.2, duration: 1.2, ease: 'power2.inOut' }, tk); sfx('pop', tk + .2, .6);
    const k1 = front(); pill(k1, 300, 1330, 'തംസ് അപ്പ് ₹20 → നികുതി ₹5.71', { size: 34, bg: C.navy, fg: '#FFFFFF' }); const k2 = front(); pill(k2, 780, 1430, 'കാമ്പ ₹10 → നികുതി ₹2.86', { size: 34, bg: RED, fg: '#FFFFFF' });
    tl.to(k1, { opacity: 1, duration: .3 }, tk + .5); tl.to(k2, { opacity: 1, duration: .3 }, wAt(si, 'നാൽപ്പത്', pS(si, 4)) - .2); sfx('thud', wAt(si, 'നാൽപ്പത്', pS(si, 4)), .6);
    [k1, k2].forEach(x => tl.to(x, { opacity: 0, duration: .3 }, sEnd(si) + .25)); tl.to(S3, { campa: 0, duration: .5, ease: 'power2.in' }, sEnd(si) + .2); },
  payoff(si) { const t0 = sStart(si) - .25; sfx('whoosh', t0, .7);
    showT(ttl('₹20 തംസ് അപ്പിൽ', 'സർക്കാരിന് ₹6', { bigSize: 140, gap: 132 }), t0);
    tl.to(S3, { sugar: 1, duration: .8, ease: 'power2.out' }, wAt(si, 'പഞ്ചസാര', pS(si, 1)) - .3);
    tl.to(S3, { camA: 6, camR: 86, camH: 30, camTY: 7, camTX: 1.5, duration: 1.4, ease: 'power2.inOut' }, t0);
    const a = front(); pill(a, 300, 1300, 'നികുതി ₹6', { size: 50, bg: RED, fg: '#FFFFFF' }); tl.to(a, { opacity: 1, duration: .3 }, wAt(si, 'ആറ്', t0) - .2);
    const b = front(); pill(b, 780, 1300, 'പഞ്ചസാര ₹1', { size: 50, bg: C.lime, fg: INK }); tl.to(b, { opacity: 1, duration: .3 }, wAt(si, 'ഒരു', pS(si, 1)) - .2); sfx('coin', wAt(si, 'ഒരു', pS(si, 1)), .5);
    const t6 = wAt(si, 'ആറിരട്ടി', pS(si, 2)) - .2; const x6 = front(); pill(x6, 540, 1430, 'മധുരത്തിന്റെ 6 ഇരട്ടി നികുതി', { size: 44, bg: C.navy, fg: '#FFFFFF' }); tl.to(x6, { opacity: 1, duration: .3 }, t6); flash(t6 + .1, .2); sfx('thud', t6 + .1, .6);
    const t1 = pS(si, 3) - .2; showT(ttl('₹20 തംസ് അപ്പ്', 'പഞ്ചസാര ₹1 · നികുതി ₹6', { bigSize: 96, gap: 116 }), t1); tl.to(x6, { opacity: 0, duration: .3 }, t1);
    tl.to(S3, { camA: 18, camR: 82, duration: DUR - t1, ease: 'sine.inOut' }, t1 + .1);
    const sr = front(); pill(sr, 540, 1430, 'ഒരു രൂപയുടെ കണക്ക് · EP 30', { size: 40, bg: C.navy, fg: '#FFFFFF' }); tl.to(sr, { opacity: 1, duration: .3 }, pE(si, 4) + .1); }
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
