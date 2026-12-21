(async function () {
const CFG = JSON.parse(document.getElementById('config').textContent);
const TIM = JSON.parse(document.getElementById('timings').textContent);
const DUR = TIM.duration, SFX = [];
const $ = id => document.getElementById(id);
const sfx = (type, t, gain = 1, extra = {}) => SFX.push(Object.assign({ type, t: +Math.max(0, t).toFixed(3), gain }, extra));
await document.fonts.ready;
for (const f of ["700 80px Oswald", "500 80px Oswald", "italic 600 80px Corm", "800 80px Baloo", "700 80px Caveat"]) { try { await document.fonts.load(f, '1983 മാരുതി ₹'); } catch (e) {} }

const sentences = CFG.sentences.map((s, si) => { const ph = TIM.phrases.filter(p => p.sentence === si); return Object.assign({}, s, { ph, words: ph.flatMap(p => p.words) }); });
const sStart = si => sentences[si].ph[0].start;
const sEnd = si => si + 1 < sentences.length ? sStart(si + 1) : DUR;
const pS = (si, j) => sentences[si].ph[Math.min(j, sentences[si].ph.length - 1)].start;
const pE = (si, j) => sentences[si].ph[Math.min(j, sentences[si].ph.length - 1)].end;
const wAt = (si, word, n = 0) => { let k = 0; for (const w of sentences[si].words) if (w.w.includes(word) && k++ === n) return w.t; return sStart(si); };

const tl = gsap.timeline({ paused: true });
tl.to({}, { duration: DUR }, 0);
const hide = (els) => tl.set(els, { opacity: 0 }, 0);
const fadeIn = (e, t, d = .35, from = {}) => { tl.set(e, Object.assign({ opacity: 0 }, from), 0); tl.to(e, Object.assign({ opacity: 1, duration: d, ease: 'power2.out' }, Object.fromEntries(Object.keys(from).map(k => [k, k === 'scale' ? 1 : 0]))), Math.max(0, t)); };
const pop = (e, t, s = 'pop') => { tl.set(e, { opacity: 0, scale: .5 }, 0); tl.to(e, { opacity: 1, scale: 1, duration: .38, ease: 'back.out(2.2)' }, Math.max(0, t)); if (s) sfx(s, t, .5); };
const slam = (e, t) => { tl.set(e, { opacity: 0, scale: 1.9 }, 0); tl.to(e, { opacity: 1, scale: 1, duration: .26, ease: 'power4.out' }, Math.max(0, t)); sfx('thud', t + .16, .8); };
const out = (e, t, d = .25) => tl.to(e, { opacity: 0, duration: d }, t);
function draw(path, t, d = .8) { const L = path.getTotalLength(); tl.set(path, { strokeDasharray: L, strokeDashoffset: L }, 0); tl.to(path, { strokeDashoffset: 0, duration: d, ease: 'power1.inOut' }, t); }
function count(elm, from, to, t, d, fmt) { const o = { v: from }; tl.set(o, { v: from }, 0); tl.to(o, { v: to, duration: d, ease: 'power2.out', onUpdate: () => elm.textContent = fmt(o.v) }, t); tl.call(() => elm.textContent = fmt(from), null, 0); }
const inr = v => Math.round(v).toLocaleString('en-IN');

// ---------------------------------------------------------------- layers: P = retro poster, A = archive split, E = editorial data
const LAY = { P: $('P'), A: $('A'), E: $('E') };
// layer switches are computed per frame from this schedule (not tweened), so seeking in any order is exact
const SCHED = []; let cur = null;
function goto(name, t, mode = 'slide') { if (cur === name) return; SCHED.push({ t: cur ? t : -1, from: cur, to: name, mode }); if (cur && mode === 'slide') sfx('whoosh', t, .7); if (cur && mode === 'cut') { tl.set($('flash'), { opacity: .7 }, t); tl.to($('flash'), { opacity: 0, duration: .35 }, t + .02); sfx('hit', t, .8); } cur = name; }
const ease3 = u => u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
function layers(t) {
  let vis = {}; let active = null;
  for (const s of SCHED) if (t >= s.t) active = s;
  Object.keys(LAY).forEach(k => vis[k] = null);
  if (active) { const u = (t - active.t) / .45;
    if (active.from && active.mode === 'slide' && u < 1) { const e = ease3(Math.max(0, u)); vis[active.to] = 1080 * (1 - e); vis[active.from] = -1080 * e; }
    else vis[active.to] = 0; }
  for (const k in LAY) { const v = vis[k]; LAY[k].style.display = v === null ? 'none' : 'block'; LAY[k].style.transform = v === null ? '' : `translateX(${v.toFixed(1)}px)`; }
}
// ---------------------------------------------------------------- our own line-art cars (side view), stroke-drawn
const NS = 'http://www.w3.org/2000/svg';
function car(svg, kind, ink, fill) {
  const g = document.createElementNS(NS, 'g'); svg.appendChild(g);
  const P = (d, extra = {}) => { const p = document.createElementNS(NS, 'path'); p.setAttribute('d', d); p.setAttribute('fill', extra.fill || 'none'); p.setAttribute('stroke', ink); p.setAttribute('stroke-width', extra.w || 7); p.setAttribute('stroke-linejoin', 'round'); p.setAttribute('stroke-linecap', 'round'); g.appendChild(p); return p; };
  const body = kind === 'old'
    ? 'M30 196 L30 142 Q32 120 62 114 L150 108 L204 60 Q212 52 228 52 L388 52 Q406 52 416 64 L470 112 L546 120 Q576 124 578 152 L578 196'
    : 'M30 196 L30 136 Q30 110 62 104 L122 98 L196 46 Q206 38 224 38 L380 38 Q400 40 414 54 L486 108 L550 118 Q580 124 582 156 L582 196';
  const paths = [P(body + ' Z', { fill })];
  paths.push(kind === 'old' ? P('M214 106 L252 66 L318 66 L318 106 Z M332 106 L332 66 L390 66 Q400 66 406 74 L438 106 Z', { w: 5 }) : P('M208 98 L246 54 L316 54 L316 98 Z M330 98 L330 54 L384 54 Q398 56 408 66 L450 100 Z', { w: 5 }));
  paths.push(P(kind === 'old' ? 'M325 112 L325 188 M240 150 L265 150 M380 150 L405 150' : 'M323 104 L323 186 M240 146 L268 146 M378 146 L406 146', { w: 4 }));
  paths.push(P(kind === 'old' ? 'M548 132 m-12 0 a12 12 0 1 0 24 0 a12 12 0 1 0 -24 0' : 'M520 126 L570 132 L566 146 L522 140 Z', { w: 4 }));
  [138, 472].forEach(x => { paths.push(P(`M${x} 196 m-44 0 a44 44 0 1 0 88 0 a44 44 0 1 0 -88 0`, { fill: ink, w: 4 })); paths.push(P(`M${x} 196 m-18 0 a18 18 0 1 0 36 0 a18 18 0 1 0 -36 0`, { fill, w: 4 })); });
  return paths;
}
function carSVG(host, kind, ink, fill, w = 600) { const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', '0 -10 610 260'); s.setAttribute('width', w); s.setAttribute('height', w * 270 / 610); host.appendChild(s); return car(s, kind, ink, fill); }

// ================================================================= scene content
const SI = {}; sentences.forEach((s, i) => SI[s.scene] = i);
// -- P (poster)
const pCar = carSVG($('pCarHost'), 'old', '#1B1B1B', '#F7C84F', 620);
const miniCars = []; for (let k = 0; k < 9; k++) { const h = document.createElement('div'); h.className = 'mini'; $('pMini').appendChild(h); carSVG(h, 'new', '#1B1B1B', '#FFF3D6', 260); miniCars.push(h); }
// -- A (archive split)
const aCar1 = carSVG($('aCar1'), 'old', '#3A2A18', '#E9D9B4', 560);
const aCar2 = carSVG($('aCar2'), 'new', '#0E3E4A', '#FFFFFF', 560);

const scenes = {
  hook(si) {
    goto('P', 0);
    hide(['#pMini', '#pBig', '#pStrip2']);
    tl.fromTo('#pSun', { rotation: 0 }, { rotation: 24, duration: 7, ease: 'none' }, 0);
    tl.fromTo('#pYear', { scale: 1.25, opacity: 0 }, { scale: 1, opacity: 1, duration: .45, ease: 'power4.out' }, 0);
    pCar.forEach(p => draw(p, .2, 1.1));
    tl.fromTo('#pStrip', { x: -1080 }, { x: 0, duration: .45, ease: 'power3.out' }, .5); sfx('whoosh', .5, .5);
    pop($('pStamp'), .9, 'thud');
    const t2 = wAt(si, 'മുപ്പത്തിമൂന്ന്');
    tl.to(['#pStripT', '#pStripL'], { opacity: 0, duration: .15 }, t2 - .2); fadeIn($('pStrip2'), t2 - .05, .2, { y: 30 }); sfx('hit', t2, .9);
  },
  then(si) {
    goto('A', sStart(si) - .15, 'slide');
    hide(['#aTag1', '#aTag2', '#aG1', '#aG2', '#aStamp', '#aY2', '#aCar2', '#aBadge', '#aSub1', '#aSub2']);
    tl.set('#aBot', { filter: 'saturate(0) brightness(1.04)' }, 0); tl.set('#aQ', { opacity: 1 }, 0);
    fadeIn($('aY1'), sStart(si), .5, { y: -30 }); sfx('shutter', sStart(si) + .1, .5);
    aCar1.forEach(p => draw(p, pS(si, 1) - .1, 1.0));
    fadeIn($('aSub1'), pS(si, 1) + .4, .4);
    pop($('aTag1'), wAt(si, 'നാൽപ്പത്തിയേഴായിരത്തി'), 'coin');
    tl.fromTo('#aTop', { scale: 1.0 }, { scale: 1.03, duration: sEnd(si) - sStart(si), ease: 'none' }, sStart(si));
  },
  gold83(si) {
    goto('E', sStart(si) - .15, 'slide');
    hide(['#eHead2', '#eBar1', '#eBar2', '#eB1v', '#eB2v', '#eB1l', '#eB2l', '#eQ', '#eChart', '#eFoot2', '#eApprox', '#eC1', '#eC2', '#eRate2', '#eKal']);
    fadeIn($('eHead'), sStart(si), .35, { y: 20 });
    pop($('eRate1'), wAt(si, 'ആയിരത്തി'), 'tick');
    const tb = pS(si, 1);
    tl.set('#eBar1', { opacity: 1, scaleY: 0 }, tb); tl.to('#eBar1', { scaleY: 1, duration: 1.1, ease: 'power2.out' }, tb); sfx('riser', tb, .4, { dur: 1.2 });
    tl.set('#eB1v', { opacity: 1 }, tb); count($('eB1v'), 0, 256, tb, 1.1, v => Math.round(v) + ' g');
    fadeIn($('eB1l'), tb + .3, .3);
    pop($('eKal'), wAt(si, 'കാൽ'), 'chime');
  },
  now(si) {
    goto('A', sStart(si) - .15, 'slide');
    tl.to('#aBot', { filter: 'saturate(1) brightness(1)', duration: .4 }, sStart(si)); out($('aQ'), sStart(si));
    fadeIn($('aY2'), sStart(si) + .05, .45, { y: 30 }); sfx('shutter', sStart(si) + .1, .5);
    tl.set('#aCar2', { opacity: 1 }, sStart(si)); aCar2.forEach(p => draw(p, sStart(si) + .2, 1.0));
    fadeIn($('aSub2'), sStart(si) + .7, .4);
    pop($('aTag2'), wAt(si, 'മൂന്ന്'), 'coin');
    // phrase 2 -> back to the data screen: 29 g next to 256 g
    const t2 = pS(si, 1) - .1; goto('E', t2, 'slide');
    tl.to('#eHead', { opacity: 0, duration: .01 }, t2 + .4); tl.to('#eRate1', { opacity: 0, duration: .01 }, t2 + .4); tl.set('#eHead2', { opacity: 1 }, t2 + .4); pop($('eRate2'), t2 + .5, 'tick');
    const tb = wAt(si, 'ഇരുപത്തിയൊമ്പത്') - .2;
    tl.set('#eBar2', { opacity: 1, scaleY: 0 }, tb); tl.to('#eBar2', { scaleY: 1, duration: .5, ease: 'power2.out' }, tb);
    tl.set('#eB2v', { opacity: 1 }, tb); count($('eB2v'), 0, 29, tb, .5, v => Math.round(v) + ' g'); fadeIn($('eB2l'), tb + .2, .3); sfx('tick', tb + .3, .6);
  },
  beat(si) {
    tl.to('#eBar2', { opacity: .25, duration: .4 }, sStart(si)); tl.to(['#eB2v', '#eB2l', '#eKal'], { opacity: .25, duration: .4 }, sStart(si));
    tl.to('#eBar1', { boxShadow: '0 0 80px 10px rgba(255,159,28,.55)', duration: .5 }, sStart(si));
    pop($('eQ'), wAt(si, 'വിറ്റാലോ') - .3, 'tick'); sfx('heartbeat', sStart(si) + .3, .7);
  },
  twist(si) {
    goto('P', sStart(si) - .08, 'cut');
    tl.set(['#pYear', '#pStrip', '#pStamp', '#pCarHost', '#pIll'], { opacity: 0 }, sStart(si) - .08);
    tl.set('#pBig', { opacity: 1 }, sStart(si) - .08); count($('pBigN'), 0, 33, sStart(si) - .05, .7, v => '₹' + Math.round(v));
    slam($('pBigS'), sStart(si) + .5);
    tl.set('#pMini', { opacity: 1 }, pS(si, 1) - .2);
    miniCars.forEach((m, k) => { const t = pS(si, 1) + k * .12; tl.set(m, { opacity: 0, y: 40 }, 0); tl.to(m, { opacity: 1, y: 0, duration: .25, ease: 'back.out(2)' }, t); sfx('pop', t, .3); });
    fadeIn($('pStrip3'), wAt(si, 'ഒമ്പത്'), .3, { y: 20 });
  },
  payoff(si) {
    goto('E', sStart(si) - .15, 'slide');
    tl.set(['#eBars', '#eQ', '#eHead2', '#eRate2', '#eKal'], { opacity: 0 }, sStart(si) + .3);
    tl.set('#eChart', { opacity: 1 }, sStart(si) + .3); tl.set('#eHead3', { opacity: 0 }, 0); fadeIn($('eHead3'), sStart(si) + .3, .3);
    tl.set(['#cCar', '#cGold'], { opacity: 0 }, 0);
    tl.set('#cCar', { opacity: 1 }, sStart(si) + .4); draw($('cCar'), sStart(si) + .4, 1.0);
    tl.set('#eC1', { opacity: 1 }, wAt(si, 'എട്ട്') - .3); count($('eC1'), 1, 8, wAt(si, 'എട്ട്') - .3, .6, v => Math.round(v) + '× കാർ');
    const tg = pS(si, 1) + .2; tl.set('#cGold', { opacity: 1 }, tg); draw($('cGold'), tg, 1.3); sfx('riser', tg, .5, { dur: 1.3 });
    const t70 = wAt(si, 'എഴുപത്'); tl.set('#eC2', { opacity: 1 }, t70 - .6); count($('eC2'), 1, 70, t70 - .6, .8, v => Math.round(v) + '× സ്വർണ്ണം'); slam($('eDot'), t70 + .1);
  },
  disclaimer(si) { pop($('eApprox'), sStart(si) + .1, 'tick'); out($('eFoot'), sStart(si) + .2, .2); fadeIn($('eFoot2'), sStart(si) + .3, .4); },
  callback(si) {
    goto('A', sStart(si) - .15, 'slide');
    tl.set(['#aTag1', '#aTag2', '#aSub1', '#aSub2'], { opacity: 0 }, sStart(si) - .15);
    pop($('aBadge'), sStart(si) + .1, 'chime');
    pop($('aG1'), pS(si, 1), 'coin'); pop($('aG2'), pS(si, 1) + .35, 'coin');
    slam($('aStamp'), wAt(si, 'വലുതായി') - .1); out($('aBadge'), wAt(si, 'വലുതായി') - .1, .1);
    tl.fromTo(['#aTop', '#aBot'], { scale: 1 }, { scale: 1.04, duration: DUR - sStart(si), ease: 'none' }, sStart(si));
  },
};
sentences.forEach((s, si) => scenes[s.scene](si));

tl.seek(DUR, false); tl.seek(0, false); layers(0);
window.seek = t => { tl.seek(Math.max(0, Math.min(DUR, t)), false); layers(t); };
window.DURATION = DUR; window.SFX = SFX.sort((a, b) => a.t - b.t); window.CONFIG = CFG;
const q = new URLSearchParams(location.search);
if (q.has('guides')) [['0', '0', '1080px', '230px'], ['0', '1520px', '1080px', '400px'], ['940px', '0', '140px', '1920px']].forEach(([l, tp, w, h]) => { const d = document.createElement('div'); Object.assign(d.style, { position: 'absolute', zIndex: 99, background: 'rgba(255,0,80,.25)', left: l, top: tp, width: w, height: h }); $('stage').appendChild(d); });
requestAnimationFrame(() => requestAnimationFrame(() => { window.READY = true; }));
})();
