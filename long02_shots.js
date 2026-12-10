// Long 02 shot list (inserted into long02_src.html at %%SHOTS%%). Times come from the voice: Si(i) = start of phrase i (build/long02/phr.txt).
const Si = (i, o = 0) => PH[i].start + o, Ei = (i, o = 0) => PH[i].end + o;
const Wi = (i, w, o = 0) => { const f = PH[i].words.find(x => x.w.replace(/[^\w-]/g, '').toLowerCase().startsWith(w.toLowerCase())); if (!f) throw new Error('no word ' + w + ' in ' + i); return f.t + o; };
const M = 'sasia', K = 'kashmir';
const MC = (m, lat, lon, h, tilt = 0, night = 0, x = {}) => Object.assign(LL(m, lat, lon), { h, tilt, night }, x);
const T = (t0, t1, txt, o = {}) => Object.assign({ t0, t1, txt }, o);
const pin = (p, t0, t1, txt, o = {}) => Object.assign({ k: 'pin', ll: PL[p] || p, t0, t1, txt }, o);
const arrow = (a, b, t0, o = {}) => Object.assign({ k: 'arrow', a: PL[a] || a, b: PL[b] || b, t0 }, o);
const ring = (p, t0, o = {}) => Object.assign({ k: 'ring', ll: PL[p] || p, t0 }, o);
const IOUT = { k: 'line', g: 'india', t0: 0, w: 1.6, thin: 1, col: '#E8C27A', a: .75 };   // India's official outline
const LOC = (t0, o = {}) => Object.assign({ k: 'line', g: 'loc', t0, w: 2.6, dash: [12, 9], col: '#FF8A6A', spark: false }, o);
const RAD = (t0, d = 0, o = {}) => [Object.assign({ k: 'line', g: 'punjab', t0, d, w: 3.2, col: '#FFD27A' }, o), Object.assign({ k: 'line', g: 'bengal', t0: t0 + (o.lag ?? 0), d, w: 3.2, col: '#FFD27A' }, o)];
// map shots for the moments with no free photo (text stays as written in each PHOTO call)
const FB = {
  sri47: { m: 'kashmir', k: a => [[a, MC('kashmir', 34.05, 74.8, .95, .45, .45, { bright: .75 })], [a + 4, MC('kashmir', 34.1, 74.8, .78, .52, .45, { bright: .75 })]],
    L: a => [IOUT, ring('srinagar', a + .6, { col: RED, r: 120 }), pin('srinagar', a + .6, 1e9, 'SRINAGAR', { col: RED, sub: 'October 1947' }),
      arrow([34.3, 73.4], [34.12, 74.5], a + 1.2, { col: '#FF9A7A', d: 1.4 }), arrow([33.6, 73.9], [33.95, 74.6], a + 1.6, { col: '#FF9A7A', d: 1.4 })] },
  iwt: { m: 'sasia', k: a => [[a, MC('sasia', 29.5, 71, .55, .5, .45, { bright: .8 })], [a + 5, MC('sasia', 27.6, 71, .5, .55, .45, { bright: .8 })]],
    L: a => [IOUT, { k: 'river', names: RIV, t0: a + .3, col: BLUE, w: 3 }, pin('karachi', a + .8, 1e9, 'KARACHI', { col: '#CFEAFF' })] },
  tash: { m: 'sasia', k: a => [[a, MC('sasia', 33, 72, .42, .5, .5, { bright: .75 })], [a + 6, MC('sasia', 33.8, 71.5, .5, .55, .55, { bright: .65 })]],
    L: a => [IOUT, LOC(0, { w: 2.6 })] },
  ref71: { m: 'sasia', k: a => [[a, MC('sasia', 23.6, 89.6, .32, .5, .55, { bright: .8 })], [a + 5, MC('sasia', 23.4, 89.2, .27, .55, .55, { bright: .8 })]],
    L: a => [IOUT, { k: 'fill', g: 'bangladesh', t0: a, col: '#C8553D', fa: .25 },
      { k: 'flow', t0: a + .4, pairs: [[[24.0, 90.0], [23.2, 88.2]], [[23.0, 89.6], [22.6, 88.3]], [[24.6, 90.5], [25.6, 91.8]], [[23.5, 91.0], [23.8, 91.5]], [[24.6, 89.4], [25.2, 88.4]]], col: '#FFD27A', n: 90, spread: 60 }] },
  simla: { m: 'sasia', k: a => [[a, MC('sasia', 31.6, 76.4, .42, .5, .45, { bright: .8 })], [a + 5, MC('sasia', 31.4, 76.9, .34, .56, .45, { bright: .8 })]],
    L: a => [IOUT, LOC(0, { w: 2.6 }), ring([31.1, 77.17], a + .5, { col: GOLD, r: 110 }), pin([31.1, 77.17], a + .5, 1e9, 'SIMLA', { col: GOLD, sub: 'July 1972' })] },
};
const PHOTO = (img, at, tr, k, text = [], x = {}) => IMG[img] ? shot(Object.assign({ at, tr, type: 'paint', img, k, text }, x))
  : FB[img] ? MAP(FB[img].m, at, tr, FB[img].k(at), FB[img].L(at), text, Object.assign({ missing: img }, x))   // no Commons photo: a deliberate map shot
  : shot(Object.assign({ at, tr, type: 'map', img: 'sasia', k: [[at, MC('sasia', 24, 79, .7, .4, .8, { bright: .4, warm: 0, bw: 0 })]], text, missing: img }, x));   // placeholder until the photo exists
const MAP = (img, at, tr, k, L = [], text = [], x = {}) => shot(Object.assign({ at, tr, type: 'map', img, k: k.map(q => [q[0], Object.assign({ warm: 0, bw: 0 }, q[1]), q[2]]), L, text }, x));
// pencil attempts across Punjab: wobbly offset copies of the line
const pencil = (n, dx, seed) => GEO.punjab.map(([lo, la], i) => [lo + dx + .12 * Math.sin(i * .35 + seed) + .05 * Math.sin(i * 1.7 + seed * 2), la]);
const DATE = (t0, t1, txt, o = {}) => T(t0, t1, txt, Object.assign({ x: 960, y: 170, size: 44, chip: 1, font: 'osw7', trackEm: .22 }, o));
const TITLE = (t0, t1, txt, o = {}) => T(t0, t1, txt, Object.assign({ x: 960, y: 540, size: 150, glow: .9, color: '#FFE3A0', scale: [1.18, 1], track: [.3, .1] }, o));

// =========================== HOOK
MAP(M, 0, 'cut', [[0, MC(M, 25, 79, .78, .45, .72, { bright: .9 })], [Si(2, -.2), MC(M, 29.5, 77, .5, .55, .62)]],
  [IOUT, ...RAD(1.0, 3.2, { lag: .4 })],
  [DATE(Si(0, .1), Si(2, -.3), '15 AUGUST 1947 · FREEDOM', { y: 170 }), DATE(Wi(1, 'still', -.1), Si(2, -.3), '17 AUGUST 1947 · THE BORDER', { y: 250, line: RED }),
   T(Wi(1, 'which', -.2), Si(2, -.3), 'WHICH COUNTRY?', { x: 960, y: 560, size: 120, glow: 1, color: '#FFE3A0', scale: [1.25, 1] })]);
sfx('riser', .6, .5, { dur: 2.4 }); sfx('hit', Wi(1, 'still', -.1), .7); sfx('thud', Wi(1, 'which', -.2), .8);
MAP(M, Si(2, -.15), 'dip', [[Si(2, -.15), MC(M, 31.3, 74.6, .2, .62, .45)], [Si(3, -.1), MC(M, 30.6, 74.4, .27, .66, .5)]],
  [IOUT, { k: 'line', g: 'punjab', t0: Si(2, .2), d: Ei(2) - Si(2), w: 4, col: '#FFD27A' }, pin('lahore', Si(2, .6), 1e9, 'LAHORE', { dx: -40, dy: -30, size: 30 }), pin('amritsar', Si(2, .9), 1e9, 'AMRITSAR', { dx: 40, dy: 34, size: 30 })],
  [T(Wi(2, 'five', -.1), Si(3, -.2), '5 WEEKS', { x: 1500, y: 300, size: 140, glow: 1, color: '#FFE3A0', scale: [1.3, 1] }), T(Wi(2, 'five', .3), Si(3, -.2), 'to draw the line', { x: 1500, y: 400, size: 44, font: 'cormI' })]);
sfx('whoosh', Si(2, -.3), .6); sfx('hit', Wi(2, 'five', -.1), .9);
MAP(M, Si(3, -.1), 'flash', [[Si(3, -.1), MC(M, 31.5, 75.5, .3, .6, .6)], [Si(5, -.2), MC(M, 32.5, 75, .2, .66, .65, { shake: 0 })]],
  [IOUT, ...RAD(0, 0), LOC(Si(4), { col: '#FF5A4A', w: 3.4 })],
  [T(Si(3), Si(5, -.3), '78 YEARS', { x: 960, y: 470, size: 190, glow: 1.2, color: '#FFE3A0', scale: [1.4, 1], track: [.4, .06] }), T(Si(4, .1), Si(5, -.3), 'IT STILL STARTS WARS', { x: 960, y: 620, size: 56, color: '#FF9A7A', trackEm: .3 })]);
sfx('hit', Si(3), 1); sfx('thud', Si(4, .2), .8);
MAP(M, Si(5, -.12), 'cut', [[Si(5, -.12), MC(M, 26, 73.5, .62, .45, .7)], [Si(8, -.3), MC(M, 27, 73, .56, .5, .7)]],
  [IOUT, ...RAD(0, 0, { a: .6 }), ring('pokhran', Si(6, .2), { col: '#FF7A3A', r: 130 }), ring('chagai', Si(6, .45), { col: '#FF7A3A', r: 130 }), pin('pokhran', Si(6, .2), Si(7, .5), '', { col: '#FF7A3A' }), pin('chagai', Si(6, .45), Si(7, .5), '', { col: '#FF7A3A' }),
   LOC(Si(7), { col: '#FF5A4A', w: 3.4 })],
  [...['1947', '1965', '1971', '1999'].map((y, i) => T(Si(5, .05 + i * .16), Si(6, -.1), y, { x: 600 + i * 240, y: 470, size: 92, chip: 1, glow: .5 })), T(Si(5, .1), Si(6, -.1), 'FOUR WARS', { x: 960, y: 640, size: 54, trackEm: .4 }),
   T(Si(6, .1), Si(7, -.1), 'TWO NUCLEAR ARMIES', { x: 960, y: 190, size: 64, color: '#FFB27A', trackEm: .25 }), T(Si(7, .2), Si(8, -.3), 'A BORDER NEVER FULLY AT PEACE', { x: 960, y: 190, size: 56, trackEm: .22 })]);
['1947', '1965', '1971', '1999'].forEach((_, i) => sfx('thud', Si(5, .05 + i * .16), .7)); sfx('boom', Si(6, .2), .7); sfx('boom', Si(6, .45), .6);
MAP(M, Si(8, -.25), 'dip', [[Si(8, -.25), MC(M, 24, 79, .7, .35, .78, { bright: .55 })], [Si(10, -.3), MC(M, 24.5, 78, .62, .4, .8, { bright: .5 })]],
  [IOUT, ...RAD(0, 0, { a: .5 })],
  [T(Si(8, .2), Si(10, -.4), 'INDIA', { x: 900, y: 500, align: 'right', size: 150, glow: 1, color: '#FFD27A', track: [.5, .14] }), T(Si(8, .2), Si(10, -.4), '·', { x: 960, y: 500, size: 150, color: '#F2C66D' }), T(Si(8, .2), Si(10, -.4), 'PAKISTAN', { x: 1020, y: 500, align: 'left', size: 150, glow: 1, color: '#BFF2CF', track: [.5, .14] }),
   T(Si(9, .1), Si(10, -.4), 'From Partition to the last war', { x: 960, y: 640, size: 54, font: 'cormI' })]);
sfx('hit', Si(8, .2), 1); sfx('shimmer', Si(9, .1), .6);

// =========================== I. WHY IT HAPPENED
MAP(M, Si(10, -.3), 'dip', [[Si(10, -.3), MC(M, 23.5, 79, .78, .4, .25, { bright: .95 })], [Si(12, -.2), MC(M, 24.5, 79, .66, .45, .25)]],
  [{ k: 'fill', g: 'india', t0: Si(10, .3), col: '#C8553D', fa: .22 }, { k: 'fill', g: 'pakistan', t0: Si(10, .3), col: '#C8553D', fa: .22, edge: false }, { k: 'fill', g: 'bangladesh', t0: Si(10, .3), col: '#C8553D', fa: .22, edge: false }],
  [T(Si(10, .2), Si(12, -.3), 'BRITISH INDIA', { x: 960, y: 190, size: 70, glow: .6, trackEm: .3 }), T(Si(11, .1), Si(12, -.3), 'almost two hundred years of British rule', { x: 960, y: 270, size: 40, font: 'cormI' })], { chapter: 'Why it happened' });
PHOTO('crowd', Si(12, -.2), 'dip', [[Si(12, -.2), { h: .9 }], [Si(15, -.3), { h: .7, v: .45 }]],
  [T(Si(12, .1), Si(15, -.3), 'HINDUS · MUSLIMS · SIKHS', { x: 960, y: 190, size: 60, trackEm: .25 }), T(Si(13, .5), Si(15, -.3), 'side by side', { x: 960, y: 270, size: 44, font: 'cormI' })]);
PHOTO('crowd2', Si(15, -.2), 'dip', [[Si(15, -.2), { h: .85 }], [Si(18, -.3), { h: .65 }]],
  [T(Si(16, .2), Si(18, -.3), 'IN A FREE INDIA,', { x: 960, y: 450, size: 70, glow: .6 }), T(Si(17, .3), Si(18, -.3), 'WHO WOULD HOLD POWER?', { x: 960, y: 560, size: 96, glow: 1, color: '#FFE3A0', scale: [1.2, 1] })]);
sfx('hit', Si(17, .3), .8);
PHOTO('gj', Si(18, -.2), 'dip', [[Si(18, -.2), { h: .55, u: .78, v: .55 }], [Si(20, -.2), { h: .45, u: .8, v: .55 }], [Si(20, .5), { h: .48, u: .3, v: .45 }], [Si(23, -.3), { h: .42, u: .3, v: .42 }]],
  [T(Si(18, .2), Si(20, -.1), 'INDIAN NATIONAL CONGRESS', { x: 1790, y: 200, size: 56, align: 'right', color: '#FFD27A' }), T(Si(19, .2), Si(20, -.1), 'Gandhi and Nehru · one united India', { x: 1790, y: 280, size: 42, font: 'cormI', align: 'right' }),
   T(Si(20, .5), Si(23, -.3), 'MUSLIM LEAGUE', { x: 130, y: 760, size: 56, align: 'left', color: '#BFF2CF' }), T(Si(20, 1.2), Si(23, -.3), 'Muhammad Ali Jinnah', { x: 130, y: 840, size: 42, font: 'cormI', align: 'left' }),
   T(Si(21, .3), Si(23, -.3), 'FEAR: OUTVOTED AS A MINORITY', { x: 130, y: 200, size: 40, align: 'left', chip: 1, trackEm: .15 })]);
PHOTO('lahore40', Si(23, -.2), 'dip', [[Si(23, -.2), { h: .85 }], [Si(25, -.2), { h: .7 }]],
  [DATE(Si(23, .2), Si(25, -.2), 'LAHORE · 23 MARCH 1940'), T(Si(24, .6), Si(25, -.2), 'separate states for the Muslim-majority regions', { x: 960, y: 900, size: 42, font: 'cormI' })]);
MAP(M, Si(25, -.2), 'dip', [[Si(25, -.2), MC(M, 25, 78, .78, .4, .3)], [Si(26, -.2), MC(M, 26, 77, .72, .45, .3)]],
  [IOUT, { k: 'fill', g: 'pakistan', t0: Si(25, .2), col: PAK, fa: .3, pulse: 1 }, { k: 'fill', g: 'bangladesh', t0: Si(25, .4), col: PAK, fa: .3, pulse: 1 },
   { k: 'pin', ll: [27.6, 68.6], t0: Si(25, .5), t1: 1e9, txt: 'WEST PAKISTAN', col: PAK, r: 0, dx: 0, dy: 0, size: 38, tcol: '#BFF2CF' },
   { k: 'pin', ll: [24.0, 90.2], t0: Si(25, .8), t1: 1e9, txt: 'EAST PAKISTAN', sub: 'today Bangladesh', col: PAK, r: 0, dx: -190, dy: 40, size: 38, tcol: '#BFF2CF' }],
  [T(Wi(25, 'pakistan', -.1), Si(26, -.3), 'PAKISTAN', { x: 960, y: 190, size: 100, glow: 1, color: '#BFF2CF', scale: [1.25, 1] })]);
sfx('hit', Wi(25, 'pakistan', -.1), .9);
MAP(M, Si(26, -.2), 'dip', [[Si(26, -.2), MC(M, 24, 80, .7, .4, .55, { bright: .7 })], [Si(31, -.2), MC(M, 24, 81, .6, .5, .6, { bright: .6 })]],
  [IOUT],
  [T(Si(26, .1), Si(28, -.2), 'BRITAIN, AFTER THE WAR', { x: 960, y: 470, size: 80, glow: .6 }), T(Si(27, .1), Si(28, -.2), 'exhausted, and ready to leave', { x: 960, y: 570, size: 48, font: 'cormI' }),
   T(Si(28, 0), Si(31, -.3), '1946 · ONE LAST PLAN', { x: 960, y: 470, size: 90, glow: .7, stamp: Si(30, 0), stampTxt: 'FAILED', sy: 610, stampSize: 80 }), T(Si(29, .3), Si(31, -.3), 'to keep India together', { x: 960, y: 380, size: 44, font: 'cormI' })]);
sfx('thud', Si(30), 1);
PHOTO('dad', Si(31, -.2), 'dip', [[Si(31, -.2), { h: .9, bw: 1, warm: .3 }], [Si(35, -.2), { h: .72, bw: 1, warm: .3 }]],
  [DATE(Si(31, .2), Si(35, -.2), '16 AUGUST 1946 · DIRECT ACTION DAY'), T(Si(33, .1), Si(35, -.2), 'CALCUTTA', { x: 960, y: 820, size: 90, glow: .5, color: '#FF9A7A' }), T(Si(34, .3), Si(35, -.2), 'thousands killed in a few days', { x: 960, y: 910, size: 42, font: 'cormI' })]);
sfx('dip', Si(33), .6);
MAP(M, Si(35, -.2), 'dip', [[Si(35, -.2), MC(M, 25, 84, .5, .5, .5)], [Si(37, -.2), MC(M, 27, 80, .62, .5, .5)]],
  [IOUT, ring('calcutta', Si(35, 0), { col: RED, r: 120 }), pin('calcutta', Si(35, 0), 1e9, 'BENGAL', { col: RED, dx: 30, dy: 40 }), ring('patna', Wi(35, 'bihar', 0), { col: RED, r: 120 }), pin('patna', Wi(35, 'bihar'), 1e9, 'BIHAR', { col: RED, dx: -30, dy: -36 }),
   ring('lahore', Si(36, 0), { col: RED, r: 120 }), pin('lahore', Si(36, 0), 1e9, 'PUNJAB', { col: RED, dx: -30, dy: -36 })], []);
sfx('boom', Si(35), .5); sfx('boom', Wi(35, 'bihar'), .5); sfx('boom', Si(36), .6);
PHOTO('mount', Si(37, -.2), 'dip', [[Si(37, -.2), { h: .85 }], [Si(39, -.2), { h: .68 }]],
  [DATE(Si(37, .2), Si(39, -.2), 'MARCH 1947'), T(Si(38, .2), Si(39, -.2), 'LORD MOUNTBATTEN', { x: 960, y: 820, size: 70, glow: .4 }), T(Si(38, .8), Si(39, -.2), 'the last Viceroy', { x: 960, y: 900, size: 42, font: 'cormI' })]);
MAP(M, Si(39, -.2), 'dip', [[Si(39, -.2), MC(M, 24, 79, .7, .35, .78, { bright: .45 })], [Si(43, -.2), MC(M, 24, 79, .62, .4, .8, { bright: .45 })]], [IOUT],
  [T(Si(39, .3), Si(43, -.3), 'JUNE 1948', { x: 960, y: 400, size: 130, glow: .3, strike: Si(40, .4), color: '#D9CDB8' }), T(Si(41, -.05), Si(43, -.3), 'AUGUST 1947', { x: 960, y: 590, size: 150, glow: 1.1, color: '#FFE3A0', scale: [1.35, 1] }),
   T(Si(42, .2), Si(43, -.3), 'less than ten weeks away', { x: 960, y: 720, size: 48, font: 'cormI' })]);
sfx('whoosh', Si(40, .4), .7); sfx('hit', Si(41), 1);
MAP(M, Si(43, -.2), 'dip', [[Si(43, -.2), MC(M, 26, 81, .72, .45, .3)], [Si(44, -.1), MC(M, 30.8, 74.6, .3, .55, .3)], [Si(45, -.1), MC(M, 30.6, 75, .3, .55, .3)], [Si(45, .5), MC(M, 23.6, 89, .3, .55, .3)], [Si(46, -.2), MC(M, 24, 87, .42, .5, .35)]],
  [IOUT, pin([31.0, 74.2], Si(44), Si(46, -.3), 'PUNJAB', { dx: 40, dy: -40, size: 44 }), pin([23.6, 89.2], Si(45, .6), Si(46, -.3), 'BENGAL', { dx: 40, dy: -40, size: 44 })], []);
PHOTO('radmap', Si(46, -.2), 'dip', [[Si(46, -.2), { h: .9, bw: .6 }], [Si(50, -.2), { h: .7, bw: .6 }]],
  [T(Si(46, .2), Si(50, -.2), 'CYRIL RADCLIFFE', { x: 960, y: 190, size: 76, glow: .5 }), T(Si(47, .3), Si(50, -.2), 'a British lawyer who had never been to India', { x: 960, y: 270, size: 42, font: 'cormI' }),
   DATE(Si(48, .1), Si(50, -.2), 'ARRIVED 8 JULY 1947', { y: 850 }), T(Si(49, .1), Si(50, -.2), 'ABOUT 5 WEEKS', { x: 960, y: 760, size: 60, color: '#FFD27A', glow: .6 })]);
MAP(M, Si(50, -.2), 'dip', [[Si(50, -.2), MC(M, 31.1, 74.6, .22, .6, .2, { bright: .9 })], [Si(53, -.2), MC(M, 30.8, 74.4, .26, .65, .25)]],
  [IOUT, ...[[-.5, 1], [.45, 2], [-.2, 3.3], [.2, 4.1]].map(([dx, sd], i) => ({ k: 'line', g: pencil(0, dx, sd), t0: Si(50, i * .5), d: 1.4, w: 1.6, thin: 1, col: '#D8D0C0', a: .7, t1: Si(52, .4), spark: false })),
   { k: 'line', g: 'punjab', t0: Si(52, .2), d: 2.2, w: 3.4, col: '#FFD27A' }],
  [T(Si(50, 0), Si(53, -.3), 'OLD MAPS', { x: 1520, y: 300, size: 64, align: 'center' }), T(Si(51, 0), Si(53, -.3), 'OLD CENSUS NUMBERS', { x: 1520, y: 390, size: 50 }), T(Si(52, .2), Si(53, -.3), 'millions of lives on every line', { x: 1520, y: 470, size: 42, font: 'cormI' })]);
sfx('tick', Si(50), .5); sfx('tick', Si(50, .5), .5); sfx('tick', Si(51), .5); sfx('tick', Si(51, .5), .5);
PHOTO('indep', Si(53, -.2), 'dip', [[Si(53, -.2), { h: .88, warm: .55 }], [Si(57, -.3), { h: .68, warm: .55 }]],
  [T(Si(53, .2), Si(57, -.4), '14 AUGUST · PAKISTAN', { x: 960, y: 170, size: 54, chip: 1, color: '#BFF2CF', trackEm: .2 }), T(Si(55, .1), Si(57, -.4), '15 AUGUST · INDIA', { x: 960, y: 260, size: 54, chip: 1, color: '#FFD27A', trackEm: .2 })]);
sfx('shimmer', Si(55, .1), .7);
shot({ at: Si(57, -.3), tr: 'black', type: 'black', text: [T(Si(57, .1), Si(59, -.3), 'BUT THE BORDER…', { x: 960, y: 470, size: 90, glow: .3, color: '#D9CDB8', track: [.35, .2] }), T(Si(58, .1), Si(59, -.3), 'WAS STILL A SECRET', { x: 960, y: 600, size: 110, glow: 1, color: '#FFE3A0', scale: [1.15, 1] })] });
sfx('heartbeat', Si(57, .2), .9); sfx('heartbeat', Si(58, .3), .9);

// =========================== II. THE LINE
MAP(M, Si(59, -.2), 'black', [[Si(59, -.2), MC(M, 31, 74.5, .25, .62, .55)], [Si(61, -.1), MC(M, 27.5, 81, .66, .55, .45)], [Si(63, -.3), MC(M, 27, 81, .62, .55, .45)]],
  [IOUT, ...RAD(Si(61, .2), 2.6, { lag: .5, w: 4 })],
  [TITLE(Si(59, .1), Si(61, -.1), '17 AUGUST 1947', { y: 500 }), T(Si(60, .1), Si(61, -.1), 'two days after freedom', { x: 960, y: 640, size: 52, font: 'cormI' }),
   T(Si(61, .4), Si(63, -.3), 'THE RADCLIFFE LINE', { x: 960, y: 180, size: 70, glow: .9, color: '#FFE3A0' }), T(Si(62, .2), Si(63, -.3), 'villages woke up on the wrong side', { x: 960, y: 260, size: 44, font: 'cormI' })], { chapter: 'The line' });
sfx('hit', Si(59, .1), 1); sfx('riser', Si(61), .6, { dur: 2.5 });
MAP(M, Si(63, -.2), 'dip', [[Si(63, -.2), MC(M, 31, 74.6, .3, .62, .4)], [Si(64, .4), MC(M, 30.6, 74.8, .3, .64, .4)], [Si(65, -.2), MC(M, 30.2, 75, .34, .64, .4)]],
  [IOUT, ...RAD(0, 0, { w: 3.6 }), { k: 'flow', t0: Si(63, 0), pairs: [[[31.9, 72.6], [31.0, 76.4]], [[31.2, 73.1], [30.4, 76.6]], [[30.6, 73.0], [29.9, 76.2]]], col: '#FFD27A', n: 70, spread: 70 },
   { k: 'flow', t0: Si(64, 0), pairs: [[[31.4, 76.3], [31.6, 72.9]], [[30.4, 76.2], [30.9, 73.2]]], col: '#BFF2CF', n: 70, spread: 70 }],
  [T(Si(63, .2), Si(65, -.3), 'HINDUS & SIKHS → EAST', { x: 1460, y: 300, size: 46, color: '#FFD27A' }), T(Si(64, .1), Si(65, -.3), 'MUSLIMS → WEST', { x: 460, y: 300, size: 46, color: '#BFF2CF' })]);
PHOTO('refug1', Si(65, -.2), 'dip', [[Si(65, -.2), { h: .9 }], [Si(67, -.2), { h: .7 }]],
  [T(Si(65, .3), Si(67, -.2), 'ONE OF THE LARGEST MIGRATIONS IN HISTORY', { x: 960, y: 190, size: 48, trackEm: .15 }), T(Si(66, .2), Si(67, -.2), '10–20 MILLION', { x: 960, y: 820, size: 130, glow: 1, color: '#FFE3A0', scale: [1.3, 1] }), T(Si(66, .7), Si(67, -.2), 'people left their homes', { x: 960, y: 920, size: 42, font: 'cormI' })]);
sfx('hit', Si(66, .2), .9);
PHOTO('train', Si(67, -.2), 'dip', [[Si(67, -.2), { h: .85, warm: .3 }], [Si(68, -.1), { h: .7, warm: .3 }]], []);
PHOTO('camp', Si(68, -.2), 'dip', [[Si(68, -.2), { h: .85, warm: .3 }], [Si(70, -.2), { h: .7, warm: .3 }]], [T(Si(68, .1), Si(70, -.3), 'FAMILIES SPLIT', { x: 960, y: 190, size: 52, trackEm: .3 })]);
MAP(M, Si(70, -.2), 'dip', [[Si(70, -.2), MC(M, 30.5, 75, .3, .6, .85, { bright: .4 })], [Si(73, -.3), MC(M, 30.5, 75, .26, .64, .88, { bright: .35 })]], [...RAD(0, 0, { a: .5 })],
  [T(Si(70, .3), Si(73, -.4), 'ESTIMATED DEATHS', { x: 960, y: 360, size: 46, trackEm: .4, color: '#D9CDB8' }), T(Si(70, 1.2), Si(73, -.4), '200,000', { x: 960, y: 500, size: 130, color: '#F4EBDD', glow: .4 }),
   T(Si(71, -.05), Si(73, -.4), 'TO 2,000,000', { x: 960, y: 650, size: 130, color: '#FF9A7A', glow: .7, scale: [1.2, 1] }), T(Si(72, .2), Si(73, -.4), 'no one knows the real number', { x: 960, y: 770, size: 46, font: 'cormI' })]);
sfx('dip', Si(70), .7);

// =========================== III. KASHMIR
MAP(M, Si(73, -.3), 'dip', [[Si(73, -.3), MC(M, 30, 76, .4, .55, .3)], [Si(74, -.1), MC(M, 34, 75.5, .16, .65, .2)], [Si(75, -.2), MC(M, 34.1, 75.4, .14, .7, .2)]],
  [IOUT], [TITLE(Si(74, -.05), Si(75, -.2), 'KASHMIR', { y: 520, size: 170 })], { chapter: 'Kashmir' });
sfx('hit', Si(74), 1);
PHOTO('hari', Si(75, -.2), 'dip', [[Si(75, -.2), { h: .85, v: .4 }], [Si(78, -.3), { h: .62, v: .32 }]],
  [T(Si(75, .2), Si(78, -.3), 'A MUSLIM-MAJORITY STATE', { x: 130, y: 720, size: 44, align: 'left', trackEm: .15 }), T(Si(76, .2), Si(78, -.3), 'MAHARAJA HARI SINGH', { x: 130, y: 800, size: 60, align: 'left', color: '#FFD27A' }),
   T(Si(76, .8), Si(78, -.3), 'a Hindu king', { x: 130, y: 875, size: 40, font: 'cormI', align: 'left' }), T(Si(77, .2), Si(78, -.3), 'WANTED TO STAY INDEPENDENT', { x: 1790, y: 190, size: 40, align: 'right', chip: 1, trackEm: .15 })]);
MAP(K, Si(78, -.2), 'dip', [[Si(78, -.2), MC(K, 34.0, 74.6, .75, .55, .15)], [Si(81, -.3), MC(K, 34.1, 74.5, .6, .62, .15)]],
  [IOUT, pin('srinagar', Si(79, 0), 1e9, 'SRINAGAR', { dx: 40, dy: -40, size: 40 }),
   arrow([34.4, 72.9], 'srinagar', Si(79, .2), { col: RED, d: 3.2, bend: .1 }), arrow([33.7, 73.0], [33.95, 74.6], Si(79, .6), { col: RED, d: 3, bend: -.12 }), arrow([34.8, 73.3], [34.25, 74.55], Si(79, 1.0), { col: RED, d: 2.8, bend: .15 })],
  [DATE(Si(78, .1), Si(81, -.3), 'OCTOBER 1947'), T(Si(79, .4), Si(81, -.3), 'ARMED TRIBESMEN FROM PAKISTAN', { x: 960, y: 880, size: 46, trackEm: .15 })]);
sfx('riser', Si(79, .2), .5, { dur: 3 });
MAP(K, Si(81, -.2), 'dip', [[Si(81, -.2), MC(K, 34.1, 74.8, .5, .5, .7, { bright: .45 })], [Si(85, -.3), MC(K, 34.1, 74.8, .42, .55, .72, { bright: .42 })]], [],
  [T(Si(81, .2), Si(83, -.2), 'HELP?', { x: 960, y: 440, size: 110, glow: .6 }), T(Si(82, .2), Si(83, -.2), 'FIRST, JOIN INDIA', { x: 960, y: 590, size: 90, glow: .9, color: '#FFD27A' }),
   T(Si(83, 0), Si(85, -.3), 'INSTRUMENT OF ACCESSION', { x: 960, y: 480, size: 100, glow: .9, color: '#FFE3A0', scale: [1.2, 1] }), DATE(Si(83, .3), Si(85, -.3), 'SIGNED 26 OCTOBER 1947', { y: 620 })]);
sfx('hit', Si(83), .9);
MAP(M, Si(85, -.2), 'dip', [[Si(85, -.2), MC(M, 31.5, 76, .3, .5, .2)], [Si(86, .8), MC(M, 33, 75.5, .26, .55, .2)]],
  [IOUT, pin('delhi', Si(85), 1e9, 'DELHI', { dx: 34, dy: 34 }), arrow('delhi', 'srinagar', Si(85, .3), { col: '#FFD27A', d: 2.2, bend: -.2 }), pin('srinagar', Si(86, .6), 1e9, 'SRINAGAR', { dx: 34, dy: -36 })],
  [DATE(Si(85, .1), Si(87, -.2), '27 OCTOBER 1947 · INDIAN TROOPS LAND', { y: 170 })]);
sfx('whoosh', Si(85, .3), .7);
PHOTO('sri47', Si(87, -.2), 'dip', [[Si(87, -.2), { h: .88 }], [Si(88, .5), { h: .7 }]], [T(Si(87, .1), Si(88, -.1), 'THE FIRST WAR', { x: 960, y: 190, size: 76, glow: .6, color: '#FFD27A' })]);
MAP(K, Si(88, -.2), 'dip', [[Si(88, -.2), MC(K, 34.2, 75.2, .9, .45, .15)], [Si(92, -.2), MC(K, 34.2, 75.0, .8, .52, .15)], [Si(94, -.3), MC(K, 34.2, 75.0, .74, .55, .15)]],
  [IOUT, LOC(Si(89, .3), { d: 3, spark: true, w: 3.4 }),
   { k: 'pin', ll: [34.45, 76.0], t0: Si(90, .3), t1: 1e9, txt: 'ADMINISTERED BY INDIA', sub: 'about two thirds', col: IND, r: 0, dx: 0, dy: 0, size: 40 },
   { k: 'pin', ll: [34.3, 73.55], t0: Si(91, .1), t1: 1e9, txt: 'BY PAKISTAN', sub: 'about one third', col: PAK, r: 0, dx: 0, dy: 0, size: 40, tcol: '#BFF2CF' }],
  [T(Si(88, .1), Si(89, -.2), 'UNITED NATIONS', { x: 960, y: 170, size: 46, chip: 1, trackEm: .3 }), DATE(Si(89, .1), Si(92, -.2), 'CEASEFIRE · 1 JANUARY 1949'),
   T(Si(92, .2), Si(94, -.3), 'THE LINE STILL DIVIDES KASHMIR', { x: 960, y: 170, size: 52, trackEm: .2 }), T(Si(93, .1), Si(94, -.3), 'BOTH CLAIM ALL OF IT', { x: 960, y: 900, size: 64, glow: .8, color: '#FFE3A0' })]);
sfx('hit', Si(89, .1), .8); sfx('thud', Si(93, .1), .9);

// =========================== IV. RIVERS, AND 1965
const RIV = ['Indus', 'Jhelum', 'Chenab', 'Ravi', 'Beas', 'Sutlej'];
MAP(M, Si(94, -.2), 'dip', [[Si(94, -.2), MC(M, 31, 74.5, .42, .58, .35)], [Si(97, -.2), MC(M, 29.5, 72.5, .5, .6, .35)]],
  [IOUT, ...RAD(0, 0, { a: .55 }), { k: 'river', names: RIV, t0: Si(95, 0), d: 4, col: BLUE, w: 3, flow: 1 }],
  [TITLE(Si(95, -.05), Si(96, .4), 'RIVERS', { y: 500, size: 140, color: '#CFEAFF' }), T(Si(96, .4), Si(97, -.2), 'they start in India and flow into Pakistan', { x: 960, y: 190, size: 44, font: 'cormI' })], { chapter: 'Rivers and the 1965 war' });
sfx('shimmer', Si(95), .8);
PHOTO('iwt', Si(97, -.2), 'dip', [[Si(97, -.2), { h: .88 }], [Si(99, -.2), { h: .7 }]],
  [DATE(Si(97, .2), Si(99, -.2), '1960 · KARACHI'), T(Si(98, .3), Si(99, -.2), 'INDUS WATERS TREATY', { x: 960, y: 820, size: 80, glow: .7, color: '#CFEAFF' }), T(Si(98, .9), Si(99, -.2), 'Nehru · Ayub Khan · the World Bank in the middle', { x: 960, y: 905, size: 40, font: 'cormI' })]);
MAP(M, Si(99, -.2), 'dip', [[Si(99, -.2), MC(M, 30.5, 74, .4, .58, .35)], [Si(102, -.2), MC(M, 30, 73.5, .44, .6, .35)]],
  [IOUT, ...RAD(0, 0, { a: .45 }), { k: 'river', names: ['Ravi', 'Beas', 'Sutlej'], t0: Si(99, 0), col: IND, w: 4 }, { k: 'river', names: ['Indus', 'Jhelum', 'Chenab'], t0: Si(100, 0), col: PAK, w: 4 }, { k: 'river', names: RIV, t0: Si(99, -.2), t1: Si(100, .2), col: BLUE, w: 2 }],
  [T(Si(99, .2), Si(102, -.2), 'INDIA', { x: 1560, y: 280, size: 70, color: '#FFD27A', glow: .6 }), T(Si(99, .5), Si(102, -.2), 'Ravi · Beas · Sutlej', { x: 1560, y: 360, size: 44, font: 'cormI' }),
   T(Si(100, .2), Si(102, -.2), 'PAKISTAN', { x: 380, y: 280, size: 70, color: '#BFF2CF', glow: .6 }), T(Si(100, .5), Si(102, -.2), 'Indus · Jhelum · Chenab', { x: 380, y: 360, size: 44, font: 'cormI' }),
   T(Si(101, .1), Si(102, -.2), 'MOST OF THE WATER', { x: 380, y: 440, size: 40, chip: 1, color: '#BFF2CF' })]);
MAP(M, Si(102, -.2), 'dip', [[Si(102, -.2), MC(M, 30, 74, .5, .55, .65, { bright: .6 })], [Si(105, -.2), MC(M, 30, 74, .44, .6, .7, { bright: .55 })]],
  [{ k: 'river', names: RIV, t0: 0, col: BLUE, w: 3, flow: 1 }],
  [T(Si(102, .1), Si(105, -.3), 'IT SURVIVED THREE WARS', { x: 960, y: 480, size: 90, glow: .7 }), T(Si(103, 0), Si(105, -.3), 'REMEMBER IT.', { x: 960, y: 610, size: 70, color: '#CFEAFF', glow: .6 })]);
MAP(K, Si(105, -.2), 'dip', [[Si(105, -.2), MC(K, 34, 74.5, .7, .55, .3)], [Si(110, -.3), MC(K, 34.1, 74.6, .58, .62, .3)]],
  [IOUT, LOC(0), ...[[[34.6, 73.2], [34.45, 74.4]], [[34.0, 73.2], [34.0, 74.5]], [[33.5, 73.5], [33.6, 74.6]], [[34.9, 73.7], [34.6, 74.6]]].map(([a, b], i) => arrow(a, b, Si(106, i * .4), { col: RED, d: 2.2, w: 4 }))],
  [TITLE(Si(105, -.05), Si(106, -.2), '1965', { y: 520, size: 200 }), T(Si(106, .2), Si(108, -.2), 'ARMED MEN ACROSS THE CEASEFIRE LINE', { x: 960, y: 880, size: 44, trackEm: .15 }), T(Si(107, .2), Si(108, -.2), 'hoping local people would rise up', { x: 960, y: 950, size: 38, font: 'cormI' }),
   T(Si(108, .2), Si(110, -.3), 'OPERATION GIBRALTAR', { x: 960, y: 170, size: 56, chip: 1, trackEm: .2 }), T(Si(109, .1), Si(110, -.3), 'THEY DID NOT RISE UP', { x: 960, y: 880, size: 50, color: '#FFD27A' })]);
sfx('hit', Si(105), 1);
PHOTO('w65', Si(110, -.2), 'flash', [[Si(110, -.2), { h: .85, shake: 0 }], [Si(111, -.3), { h: .7 }]], [T(Si(110, .2), Si(111, -.3), 'A FULL WAR', { x: 960, y: 190, size: 80, glow: .7, color: '#FF9A7A' })]);
sfx('boom', Si(110), .8);
MAP(M, Si(111, -.2), 'dip', [[Si(111, -.2), MC(M, 31.4, 74.6, .2, .62, .3)], [Si(113, -.3), MC(M, 31.5, 74.5, .17, .66, .3)]],
  [IOUT, ...RAD(0, 0), pin('lahore', Si(111, .2), 1e9, 'LAHORE', { dx: -40, dy: -40, size: 40 }), pin('amritsar', Si(111, .2), 1e9, 'AMRITSAR', { dx: 40, dy: 40 }),
   arrow([31.75, 75.45], [31.56, 74.45], Si(112, 0), { col: '#FFD27A', d: 1.8, w: 6 }), arrow([31.2, 75.4], [31.45, 74.5], Si(112, .3), { col: '#FFD27A', d: 1.8, w: 6, bend: -.15 })],
  [T(Si(111, 0), Si(113, -.3), 'TANKS IN PUNJAB', { x: 960, y: 170, size: 56, chip: 1, trackEm: .2 })]);
sfx('boom', Si(111, .3), .6); sfx('boom', Si(112, .4), .6);
MAP(M, Si(113, -.2), 'dip', [[Si(113, -.2), MC(M, 31, 75, .3, .6, .75, { bright: .45 })], [Si(115, -.3), MC(M, 31, 75, .26, .62, .78, { bright: .4 })]], [...RAD(0, 0, { a: .5 })],
  { 0: 0 } && [], { counter: { t0: Si(113, .2), t1: Si(115, -.3), from: 1, to: 17, d: 1.6, x: 960, y: 470, size: 220, label: 'DAYS' }, text: [T(Si(114, .2), Si(115, -.3), 'UN CEASEFIRE', { x: 960, y: 720, size: 56, chip: 1, trackEm: .25 })] });
for (let i = 1; i <= 17; i++) sfx('tick', Si(113, .2) + 1.6 * (1 - Math.pow(1 - i / 17, 1 / 3)) , .35);
PHOTO('tash', Si(115, -.2), 'dip', [[Si(115, -.2), { h: .88 }], [Si(117, -.2), { h: .72 }], [Si(119, -.3), { h: .62, bright: .7, bw: 1 }]],
  [DATE(Si(115, .2), Si(117, -.2), 'TASHKENT · JANUARY 1966'), T(Si(116, .4), Si(117, -.2), 'Shastri and Ayub Khan sign a peace agreement', { x: 960, y: 900, size: 42, font: 'cormI' }),
   T(Si(117, .2), Si(119, -.4), 'LAL BAHADUR SHASTRI', { x: 960, y: 820, size: 66, color: '#F4EBDD' }), T(Si(118, 0), Si(119, -.4), 'died in Tashkent, hours later', { x: 960, y: 900, size: 42, font: 'cormI' })]);
sfx('dip', Si(117, .2), .7);

// =========================== V. 1971
MAP(M, Si(119, -.3), 'dip', [[Si(119, -.3), MC(M, 25, 80, .82, .4, .3)], [Si(124, -.3), MC(M, 25, 80.5, .74, .45, .3)]],
  [IOUT, { k: 'fill', g: 'pakistan', t0: Si(119, .5), col: PAK, fa: .3 }, { k: 'fill', g: 'bangladesh', t0: Si(120, 0), col: PAK, fa: .3 },
   { k: 'span', a: [29.5, 74.2], b: [24.2, 88.7], t0: Si(121, .2), d: 1.6, txt: '≈ 1,600 KM OF INDIA', col: '#FFE3A0', dy: -40 }],
  [T(Si(119, .3), Si(124, -.3), 'PAKISTAN, 1947', { x: 960, y: 170, size: 60, glow: .5, trackEm: .25 }), T(Si(120, .1), Si(124, -.3), 'WEST PAKISTAN', { x: 330, y: 470, size: 54, color: '#BFF2CF' }), T(Si(120, .4), Si(124, -.3), 'EAST PAKISTAN', { x: 1630, y: 560, size: 54, color: '#BFF2CF' }),
   T(Si(122, .2), Si(124, -.3), 'held the power', { x: 330, y: 545, size: 42, font: 'cormI' }), T(Si(123, .3), Si(124, -.3), 'more of the people', { x: 1630, y: 635, size: 42, font: 'cormI' })], { chapter: '1971: a new country' });
PHOTO('mujib', Si(124, -.2), 'dip', [[Si(124, -.2), { h: .85, v: .4 }], [Si(128, -.3), { h: .65, v: .35 }]],
  [DATE(Si(124, .1), Si(128, -.3), '1970 ELECTION'), T(Si(125, .2), Si(128, -.3), 'SHEIKH MUJIBUR RAHMAN', { x: 960, y: 800, size: 64, color: '#BFF2CF' }), T(Si(126, .2), Si(128, -.3), 'Awami League, from the east, wins a majority', { x: 960, y: 880, size: 42, font: 'cormI' }),
   T(Si(127, .3), Si(128, -.3), 'POWER NOT HANDED OVER', { x: 960, y: 280, size: 56, chip: 1, color: '#FF9A7A', trackEm: .15 })]);
PHOTO('ref71', Si(128, -.2), 'dip', [[Si(128, -.2), { h: .88 }], [Si(131, -.3), { h: .68 }]],
  [DATE(Si(128, .1), Si(130, -.2), 'MARCH 1971 · THE CRACKDOWN'), T(Si(130, .1), Si(131, -.3), '10 MILLION', { x: 960, y: 800, size: 130, glow: 1, color: '#FFE3A0', scale: [1.25, 1] }), T(Si(130, .6), Si(131, -.3), 'refugees crossed into India', { x: 960, y: 900, size: 42, font: 'cormI' })]);
sfx('hit', Si(130, .1), .8);
MAP(M, Si(131, -.2), 'dip', [[Si(131, -.2), MC(M, 30, 76, .4, .55, .7)], [Si(134, -.2), MC(M, 30, 76.5, .44, .58, .7)]],
  [IOUT, ...['amritsar', 'pathankot', 'srinagar', 'agra'].map((p, i) => ring(p, Si(132, .2 + i * .35), { col: RED, r: 110 })), ...['amritsar', 'pathankot', 'srinagar', 'agra'].map((p, i) => pin(p, Si(132, .2 + i * .35), 1e9, '', { col: RED }))],
  [DATE(Si(131, .1), Si(133, -.1), '3 DECEMBER 1971'), T(Si(132, .2), Si(133, -.1), 'AIR STRIKES ON INDIAN AIRBASES', { x: 960, y: 880, size: 46, trackEm: .15 }), T(Si(133, 0), Si(134, -.3), 'INDIA GOES TO WAR', { x: 960, y: 520, size: 110, glow: 1, color: '#FFE3A0', scale: [1.25, 1] })]);
['amritsar', 'pathankot', 'srinagar', 'agra'].forEach((p, i) => sfx('boom', Si(132, .2 + i * .35), .5)); sfx('hit', Si(133), 1);
MAP(M, Si(134, -.2), 'dip', [[Si(134, -.2), MC(M, 23.9, 90, .2, .58, .3)], [Si(137, -.3), MC(M, 23.85, 90.3, .16, .62, .3)]],
  [IOUT, { k: 'fill', g: 'bangladesh', t0: 0, col: PAK, fa: .15 }, pin('dhaka', Si(135, 0), 1e9, 'DHAKA', { dx: 40, dy: -40, size: 44 }),
   ...[[[25.6, 88.7], 'dhaka', -.12], [[22.9, 88.6], 'dhaka', .15], [[25.1, 91.8], 'dhaka', .1], [[24.3, 92.0], 'dhaka', -.1], [[23.1, 91.6], 'dhaka', .12]].map(([a, b, bd], i) => arrow(a, b, Si(135, .2 + i * .25), { col: '#FFD27A', d: 2.6, w: 5, bend: bd }))],
  [T(Si(135, .2), Si(136, -.1), 'INDIAN FORCES AND BANGLADESHI FIGHTERS', { x: 960, y: 170, size: 44, chip: 1, trackEm: .12 }),
   T(Si(136, 0), Si(137, -.3), '13 DAYS', { x: 960, y: 480, size: 150, glow: 1, color: '#FFE3A0', scale: [1.3, 1] }), DATE(Si(136, .6), Si(137, -.3), '16 DECEMBER 1971', { y: 620 })]);
sfx('riser', Si(135, .2), .5, { dur: 2.5 }); sfx('hit', Si(136), .9);
PHOTO('surr', Si(137, -.2), 'dip', [[Si(137, -.2), { h: .88 }], [Si(139, -.3), { h: .68 }]],
  [T(Si(137, .2), Si(139, -.3), 'SURRENDER IN DHAKA', { x: 960, y: 190, size: 60, glow: .5, trackEm: .2 }), T(Si(138, .2), Si(139, -.3), '93,000', { x: 960, y: 800, size: 140, glow: 1, color: '#FFE3A0', scale: [1.3, 1] }), T(Si(138, .7), Si(139, -.3), 'prisoners of war', { x: 960, y: 905, size: 44, font: 'cormI' })]);
sfx('hit', Si(138, .2), .9);
MAP(M, Si(139, -.2), 'dip', [[Si(139, -.2), MC(M, 23.8, 90.2, .26, .5, .25)], [Si(141, -.3), MC(M, 23.8, 90.2, .22, .55, .2)]],
  [IOUT, { k: 'fill', g: 'bangladesh', t0: Si(140, -.1), col: '#2FB36A', fa: .45, pulse: 1 }],
  [T(Si(139, .2), Si(140, -.1), 'A NEW COUNTRY', { x: 960, y: 190, size: 56, trackEm: .3 }), TITLE(Si(140, -.05), Si(141, -.3), 'BANGLADESH', { y: 540, size: 150, color: '#C9F5D6' })]);
sfx('hit', Si(140), 1); sfx('shimmer', Si(140, .1), .8);
PHOTO('simla', Si(141, -.2), 'dip', [[Si(141, -.2), { h: .88 }], [Si(144, -.3), { h: .68 }]],
  [DATE(Si(141, .1), Si(144, -.3), 'SIMLA · 1972'), T(Si(142, .2), Si(144, -.3), 'INDIRA GANDHI · ZULFIKAR ALI BHUTTO', { x: 960, y: 820, size: 54 }), T(Si(143, .2), Si(144, -.3), 'settle it between ourselves', { x: 960, y: 900, size: 42, font: 'cormI' })]);
MAP(K, Si(144, -.2), 'dip', [[Si(144, -.2), MC(K, 34.2, 75, .85, .5, .2)], [Si(146, -.3), MC(K, 34.3, 75.2, .76, .56, .2)]],
  [IOUT, LOC(0, { w: 3.2 }), { k: 'pin', ll: [34.95, 74.3], t0: Si(145, -.05), t1: 1e9, txt: 'LINE OF CONTROL', col: '#FF8A6A', r: 0, dx: 0, dy: 0, size: 54, tcol: '#FFD2C2' }],
  [T(Si(144, .2), Si(145, -.2), 'THE CEASEFIRE LINE GETS A NEW NAME', { x: 960, y: 170, size: 46, trackEm: .15 })]);
sfx('hit', Si(145), .9);

// =========================== VI. HIGHER: SIACHEN, THE BOMB, KARGIL
PHOTO('siachen', Si(146, -.2), 'dip', [[Si(146, -.2), { h: .9, bw: .2, warm: .1 }], [Si(148, -.2), { h: .72, bw: .2, warm: .1 }]],
  [T(Si(146, .2), Si(148, -.3), 'THE FIGHTING MOVED HIGHER', { x: 960, y: 190, size: 56, trackEm: .2 }), TITLE(Si(147, -.05), Si(148, -.2), '1984', { y: 560, size: 180, color: '#E8F4FF' })], { chapter: 'Siachen, the bomb, Kargil' });
sfx('hiss', Si(146), .5);
MAP(K, Si(148, -.2), 'dip', [[Si(148, -.2), MC(K, 34.9, 76.3, .55, .6, .15)], [Si(151, -.3), MC(K, 35.2, 76.9, .32, .7, .15)]],
  [IOUT, LOC(0), pin('siachen', Si(148, .4), 1e9, 'SIACHEN GLACIER', { dx: -40, dy: -50, size: 44, sub: 'over 6,000 m', col: BLUE, pulse: 1 })],
  [T(Si(150, .2), Si(151, -.3), 'PAKISTAN MOVES ITS OWN TROOPS', { x: 960, y: 900, size: 44, chip: 1, trackEm: .12 })]);
PHOTO('siachen2', Si(151, -.2), 'dip', [[Si(151, -.2), { h: .88, bw: .3 }], [Si(152, -.2), { h: .72, bw: .3 }]],
  [T(Si(151, .3), Si(152, -.2), 'THE COLD KILLS MORE THAN BULLETS', { x: 960, y: 820, size: 60, glow: .4, color: '#E8F4FF' })]);
MAP(M, Si(152, -.2), 'dip', [[Si(152, -.2), MC(M, 27.5, 69, .42, .55, .75)], [Si(158, -.3), MC(M, 27.8, 68.8, .38, .6, .78)]],
  [IOUT, ring('pokhran', Si(154, .2), { col: '#FF7A3A', r: 220, n: 4, dur: 2.6 }), pin('pokhran', Si(154, .2), 1e9, 'POKHRAN', { col: '#FF7A3A', dx: 40, dy: -40, sub: '11 & 13 May 1998' }),
   ring('chagai', Si(156, .1), { col: '#FF7A3A', r: 220, n: 4, dur: 2.6 }), pin('chagai', Si(156, .1), 1e9, 'CHAGAI', { col: '#FF7A3A', dx: 40, dy: -40, sub: '28 May 1998' })],
  [TITLE(Si(152, 0), Si(153, -.1), 'THE BOMB', { y: 520, size: 160, color: '#FFC9A0' }), DATE(Si(153, 0), Si(157, -.2), 'MAY 1998'), T(Si(157, .2), Si(158, -.3), 'ANY WAR COULD BECOME A NUCLEAR WAR', { x: 960, y: 880, size: 52, color: '#FFB27A', trackEm: .12 })]);
sfx('boom', Si(154, .2), 1); sfx('boom', Si(156, .1), 1);
PHOTO('lahore99', Si(158, -.2), 'dip', [[Si(158, -.2), { h: .88, bw: .3 }], [Si(161, -.3), { h: .7, bw: .3 }]],
  [DATE(Si(158, .1), Si(161, -.3), 'LAHORE · FEBRUARY 1999'), T(Si(159, .2), Si(161, -.3), 'VAJPAYEE TAKES THE BUS', { x: 960, y: 820, size: 60 }), T(Si(160, .2), Si(161, -.3), 'and signs a peace declaration', { x: 960, y: 900, size: 42, font: 'cormI' })]);
MAP(K, Si(161, -.2), 'dip', [[Si(161, -.2), MC(K, 34.5, 75.9, .4, .65, .15)], [Si(164, -.3), MC(K, 34.5, 75.95, .28, .72, .15)]],
  [IOUT, LOC(0), pin('kargil', Si(162, 0), 1e9, 'KARGIL', { dx: 40, dy: 40, size: 40 }), pin('drass', Si(162, .2), 1e9, 'DRASS', { dx: -40, dy: 40, size: 36 }),
   ...[[34.62, 75.85], [34.68, 76.05], [34.66, 76.3], [34.55, 75.6], [34.72, 76.5]].map((p, i) => pin(p, Wi(162, 'armed', i * .15), 1e9, '', { col: RED, r: 7, pulse: 1, dotCol: '#FF8A7A' }))],
  [DATE(Si(161, 0), Si(164, -.3), 'MAY 1999 · THREE MONTHS LATER'), T(Si(162, .5), Si(163, -.1), 'ARMED MEN ON THE PEAKS', { x: 960, y: 880, size: 50 }),
   T(Si(163, 0), Si(164, -.3), 'INDIA SAYS: PAKISTANI SOLDIERS DRESSED AS MILITANTS', { x: 960, y: 880, size: 42, chip: 1, trackEm: .1 })]);
PHOTO('tiger', Si(164, -.2), 'dip', [[Si(164, -.2), { h: .9, bw: .3 }], [Si(168, -.3), { h: .66, bw: .3, v: .4 }]],
  [T(Si(164, .2), Si(166, -.2), 'ONE RIDGE AT A TIME', { x: 960, y: 190, size: 60, glow: .4 }), T(Si(165, .3), Si(166, -.2), 'in thin air', { x: 960, y: 270, size: 42, font: 'cormI' }),
   DATE(Si(166, 0), Si(168, -.2), 'JULY 1999 · THE HEIGHTS RETAKEN', { y: 170 })]);
MAP(K, Si(168, -.2), 'dip', [[Si(168, -.2), MC(K, 34.5, 76, .4, .65, .8, { bright: .4 })], [Si(169, .6), MC(K, 34.5, 76, .35, .68, .82, { bright: .38 })]], [],
  [], { counter: { t0: Si(168, .3), t1: Si(169, -.3), from: 0, to: 527, d: 2, x: 960, y: 480, size: 220, label: 'INDIAN SOLDIERS KILLED', color: '#F4EBDD', glow: .4 } });
sfx('dip', Si(168), .7);

// =========================== VII. ATTACKS AND STRIKES
PHOTO('parl', Si(169, -.3), 'dip', [[Si(169, -.3), { h: .88, bw: .5 }], [Si(172, -.3), { h: .7, bw: .5 }]],
  [T(Si(169, .2), Si(170, -.1), 'THE FIGHTING CHANGED SHAPE', { x: 960, y: 190, size: 56, trackEm: .2 }), DATE(Si(170, 0), Si(172, -.3), 'DECEMBER 2001'), T(Si(171, .1), Si(172, -.3), 'PARLIAMENT ATTACKED', { x: 960, y: 820, size: 70, color: '#FF9A7A', glow: .4 })], { chapter: 'Attacks and strikes' });
sfx('hit', Si(171), .8);
PHOTO('taj', Si(172, -.2), 'dip', [[Si(172, -.2), { h: .88, bw: .4 }], [Si(175, -.3), { h: .68, bw: .4 }]],
  [DATE(Si(172, .2), Si(175, -.3), 'MUMBAI · NOVEMBER 2008'), T(Si(173, 0), Si(174, -.1), 'THREE DAYS', { x: 960, y: 820, size: 70 }),
   T(Si(174, .1), Si(175, -.3), '166', { x: 960, y: 790, size: 150, glow: .8, color: '#FFE3A0', scale: [1.3, 1] }), T(Si(174, .5), Si(175, -.3), 'people killed', { x: 960, y: 900, size: 44, font: 'cormI' })]);
MAP(M, Si(175, -.2), 'dip', [[Si(175, -.2), MC(M, 27, 74, .55, .5, .78, { bright: .5 })], [Si(177, -.3), MC(M, 27, 74, .5, .55, .8, { bright: .45 })]], [IOUT],
  [T(Si(175, .1), Si(177, -.3), 'INDIA: GROUPS BASED IN PAKISTAN', { x: 960, y: 450, size: 60, chip: 1, color: '#FFD27A', trackEm: .12 }), T(Si(176, .1), Si(177, -.3), 'PAKISTAN: NO STATE ROLE', { x: 960, y: 590, size: 60, chip: 1, color: '#BFF2CF', trackEm: .12 })]);
MAP(K, Si(177, -.2), 'dip', [[Si(177, -.2), MC(K, 34.1, 74.3, .4, .6, .2)], [Si(180, -.3), MC(K, 34.15, 74.15, .32, .66, .2)]],
  [IOUT, LOC(0, { w: 3 }), pin('uri', Si(177, .4), 1e9, 'URI · 2016', { dx: 40, dy: 40, size: 40, col: RED, pulse: 1, sub: '19 soldiers killed' }),
   ...[[[34.2, 74.15], [34.32, 73.9]], [[33.95, 74.2], [34.0, 73.95]], [[34.5, 74.35], [34.62, 74.1]]].map(([a, b], i) => arrow(a, b, Si(179, .4 + i * .3), { col: '#FFD27A', d: 1.2, w: 5, boom: 1 }))],
  [T(Si(179, .3), Si(180, -.3), 'WHAT INDIA CALLED SURGICAL STRIKES', { x: 960, y: 170, size: 48, chip: 1, trackEm: .12 })]);
sfx('boom', Si(179, 1.6), .5); sfx('boom', Si(179, 1.9), .5);
MAP(K, Si(180, -.2), 'dip', [[Si(180, -.2), MC(K, 34.0, 74.5, .5, .58, .25)], [Si(182, -.2), MC(K, 34.2, 74.2, .55, .6, .25)], [Si(184, -.3), MC(K, 34.3, 74.0, .5, .62, .3)]],
  [IOUT, LOC(0), pin('pulwama', Si(181, .2), 1e9, 'PULWAMA', { dx: 40, dy: 40, size: 40, col: RED, pulse: 1, sub: '40 paramilitary police killed' }),
   arrow([33.6, 75.4], 'balakot', Si(182, .4), { col: '#FFD27A', d: 2, w: 5, boom: 1, bend: .2 }), pin('balakot', Si(182, 2.2), 1e9, 'BALAKOT', { dx: 40, dy: -40, size: 40, sub: 'inside Pakistan' })],
  [DATE(Si(180, 0), Si(182, -.1), 'FEBRUARY 2019'), DATE(Si(182, 0), Si(184, -.3), '26 FEBRUARY 2019 · INDIAN JETS')]);
sfx('whoosh', Si(182, .4), .7); sfx('boom', Si(182, 2.4), .7);
PHOTO('abhi', Si(184, -.2), 'dip', [[Si(184, -.2), { h: .88, bw: .2 }], [Si(188, -.3), { h: .66, bw: .2, v: .4 }]],
  [T(Si(184, .2), Si(186, -.2), 'THE AIR FORCES CLASH', { x: 960, y: 190, size: 60 }), T(Si(186, 0), Si(188, -.3), 'ABHINANDAN VARTHAMAN', { x: 960, y: 820, size: 70, color: '#FFD27A', glow: .4 }),
   T(Si(187, .2), Si(188, -.3), 'captured, then sent home two days later', { x: 960, y: 900, size: 42, font: 'cormI' })]);
MAP(K, Si(188, -.2), 'dip', [[Si(188, -.2), MC(K, 34.2, 75.4, .95, .45, .3)], [Si(191, -.3), MC(K, 34.2, 75.4, .85, .5, .3)]],
  [IOUT, LOC(0), { k: 'line', g: 'jk', t0: Si(188, .3), d: 2, w: 3, col: '#FFD27A' }],
  [DATE(Si(188, 0), Si(190, -.1), '5 AUGUST 2019'), T(Si(188, .8), Si(190, -.1), 'ARTICLE 370 ENDED', { x: 960, y: 880, size: 70, glow: .6, color: '#FFE3A0' }),
   T(Si(190, 0), Si(191, -.3), 'PAKISTAN PROTESTS, CUTS TRADE', { x: 960, y: 880, size: 54, chip: 1, color: '#BFF2CF', trackEm: .12 })]);

// =========================== VIII. THE LAST WAR
PHOTO('baisaran', Si(191, -.3), 'dip', [[Si(191, -.3), { h: .9, bw: 0, warm: .2 }], [Si(193, .5), { h: .75, bw: .6, warm: .2 }], [Si(195, -.3), { h: .66, bw: .9, bright: .7 }]],
  [DATE(Si(191, .1), Si(195, -.3), '22 APRIL 2025'), T(Si(192, 0), Si(193, -.1), 'PAHALGAM, KASHMIR', { x: 960, y: 820, size: 70, glow: .4 }),
   T(Si(193, .1), Si(195, -.3), '26', { x: 960, y: 770, size: 160, glow: .7, color: '#F4EBDD' }), T(Si(193, .6), Si(195, -.3), 'killed · most of them tourists', { x: 960, y: 900, size: 44, font: 'cormI' })], { chapter: 'The last war' });
sfx('dip', Si(193, .1), .8);
MAP(M, Si(195, -.2), 'dip', [[Si(195, -.2), MC(M, 30.5, 73.5, .42, .58, .35)], [Si(198, -.3), MC(M, 30.3, 73.2, .38, .62, .5)]],
  [IOUT, ...RAD(0, 0, { a: .5 }), { k: 'river', names: RIV, t0: 0, t1: Si(197, .4), col: BLUE, w: 3, flow: 1 }, { k: 'river', names: RIV, t0: Si(197, .2), col: '#58708A', w: 2 }],
  [T(Si(196, .1), Si(198, -.3), 'FOR THE FIRST TIME IN 65 YEARS', { x: 960, y: 170, size: 46, trackEm: .2 }),
   T(Si(197, -.1), Si(198, -.3), 'INDUS WATERS TREATY', { x: 960, y: 480, size: 90, glow: .7, color: '#CFEAFF', stamp: Si(197, .9), stampTxt: 'IN ABEYANCE', sy: 610, stampSize: 70 })]);
sfx('thud', Si(197, .9), 1);
const SITES = [[29.4, 71.68], [31.8, 74.26], [34.37, 73.47], [33.5, 73.9], [32.5, 74.5]];
const INSIDE = [[32.4, 75.6], [31.4, 75.1], [32.0, 75.3], [32.9, 74.95], [30.8, 74.3]];
const TARGI = [[32.73, 74.86], [31.63, 74.87], [32.27, 75.65], [32.93, 75.14], [30.9, 75.85]];
MAP(M, Si(198, -.2), 'dip', [[Si(198, -.2), MC(M, 31.8, 74, .3, .62, .85)], [Si(202, -.3), MC(M, 31.5, 73.7, .34, .65, .85)]],
  [IOUT, LOC(0, { a: .8 }), ...RAD(0, 0, { a: .6 }), ...SITES.map((s, i) => arrow(INSIDE[i], s, Si(200, .1 + i * .35), { col: '#FFB547', d: 1.3, w: 4, boom: 1, bend: .12 }))],
  [DATE(Si(198, .1), Si(200, -.2), '7 MAY 2025 · AFTER MIDNIGHT'), T(Si(199, 0), Si(202, -.3), 'OPERATION SINDOOR', { x: 960, y: 260, size: 90, glow: 1, color: '#FFD27A', scale: [1.2, 1] }),
   T(Si(200, .4), Si(202, -.3), 'INDIA: TERRORIST CAMPS', { x: 130, y: 860, size: 46, chip: 1, align: 'left', color: '#FFD27A', trackEm: .1 }), T(Si(201, .1), Si(202, -.3), 'PAKISTAN: CIVILIANS KILLED', { x: 1790, y: 860, size: 46, chip: 1, align: 'right', color: '#BFF2CF', trackEm: .1 })]);
sfx('hit', Si(199), 1); SITES.forEach((_, i) => sfx('boom', Si(200, 1.4 + i * .35), .55));
MAP(M, Si(202, -.2), 'dip', [[Si(202, -.2), MC(M, 31.6, 74.3, .36, .62, .85)], [Si(205, -.3), MC(M, 31.6, 74.3, .3, .68, .85)]],
  [IOUT, LOC(0, { a: .8 }), ...RAD(0, 0, { a: .6 }),
   ...[0, 1, 2, 3].map(i => arrow(INSIDE[i], SITES[(i + 1) % 5], Si(202, .2 + i * .5), { col: '#FFB547', d: 1.2, w: 3, boom: 1, bend: .15 })),
   ...[0, 1, 2, 3].map(i => arrow([31.9 - i * .5, 73.2 + i * .1], TARGI[i], Si(202, .45 + i * .5), { col: '#7BE0A0', d: 1.2, w: 3, boom: 1, bend: -.15 })),
   ring('rawalpindi', Si(203, .2), { col: '#FFB547', r: 90 }), ring('sargodha', Si(203, .5), { col: '#FFB547', r: 90 }), ring('pathankot', Si(203, .35), { col: '#7BE0A0', r: 90 }), ring('udhampur', Si(203, .65), { col: '#7BE0A0', r: 90 })],
  [T(Si(202, .1), Si(205, -.3), 'FOUR DAYS · DRONES AND MISSILES BOTH WAYS', { x: 960, y: 170, size: 46, chip: 1, trackEm: .12 }),
   T(Si(204, .2), Si(205, -.3), 'OPERATION BUNYAN-UM-MARSOOS', { x: 960, y: 880, size: 60, glow: .7, color: '#BFF2CF' })]);
[0, 1, 2, 3].forEach(i => { sfx('boom', Si(202, 1.4 + i * .5), .45); sfx('boom', Si(202, 1.65 + i * .5), .45); });
MAP(M, Si(205, -.2), 'dip', [[Si(205, -.2), MC(M, 31, 74.5, .4, .6, .6, { bright: .5 })], [Si(210, -.3), MC(M, 31, 74.5, .34, .66, .7, { bright: .45 })]], [IOUT, LOC(0, { a: .7 }), ...RAD(0, 0, { a: .5 })],
  [DATE(Si(205, 0), Si(208, -.2), '10 MAY 2025 · CEASEFIRE'), T(Si(206, .3), Si(208, -.2), 'agreed by the two army chiefs of operations', { x: 960, y: 250, size: 42, font: 'cormI' }),
   T(Si(207, .1), Si(208, -.2), 'BOTH SIDES CLAIMED VICTORY', { x: 960, y: 540, size: 76, glow: .5 }),
   T(Si(208, 0), Si(210, -.3), 'THE LAST WAR.', { x: 960, y: 480, size: 130, glow: 1, color: '#FFE3A0', scale: [1.2, 1] }), T(Si(209, -.05), Si(210, -.3), 'SO FAR.', { x: 960, y: 640, size: 110, glow: 1.2, color: '#FF9A7A', scale: [1.4, 1] })]);
sfx('hit', Si(208), .9); sfx('thud', Si(209), 1);

// =========================== IX. NOW, AND THE CALLBACK
MAP(M, Si(210, -.2), 'dip', [[Si(210, -.2), MC(M, 29, 72, .5, .55, .55)], [Si(212, -.2), MC(M, 27, 70, .5, .55, .55)], [Si(213, .5), MC(M, 22, 66.5, .4, .58, .5)]],
  [IOUT, { k: 'river', names: RIV, t0: 0, col: '#58708A', w: 2 }, pin('sea', Si(213, .2), 1e9, 'ARABIAN SEA', { dx: 40, dy: -40, size: 40, col: BLUE, pulse: 1, sub: 'September 2026 · two navies, a tense confrontation' })],
  [T(Si(210, .1), Si(212, -.2), 'IT HAS NOT ENDED', { x: 960, y: 480, size: 100, glow: .8 }), T(Si(211, .1), Si(212, -.2), 'the treaty is still on hold', { x: 960, y: 600, size: 48, font: 'cormI' })], { chapter: 'Where it stands' });
PHOTO('wagah', Si(214, -.2), 'dip', [[Si(214, -.2), { h: .88, bw: .3 }], [Si(217, -.3), { h: .66, bw: .4 }]],
  [T(Si(214, .2), Si(217, -.3), 'SOLDIERS STILL FACE EACH OTHER', { x: 960, y: 190, size: 56, trackEm: .2 }), T(Si(216, 0), Si(217, -.3), 'a few hundred metres apart', { x: 960, y: 270, size: 44, font: 'cormI' })]);
MAP(M, Si(217, -.2), 'slow', [[Si(217, -.2), MC(M, 31, 74.6, .2, .66, .55)], [Si(221, -.3), MC(M, 27.5, 79, .6, .55, .65)], [DUR, MC(M, 24.5, 79, .82, .45, .75, { bright: .85 })]],
  [IOUT, ...RAD(Si(218, .3), 3, { lag: .6, w: 3.8 }), LOC(Si(219, .5), { col: '#FF5A4A', w: 3 })],
  [T(Si(217, .1), Si(219, -.2), '1947', { x: 1500, y: 330, size: 120, glow: .7, color: '#FFE3A0' }), T(Si(218, .3), Si(219, -.2), 'a line drawn in five weeks', { x: 1500, y: 430, size: 44, font: 'cormI' }),
   T(Si(220, .2), Si(221, -.2), 'their grandchildren still live with it', { x: 960, y: 190, size: 46, font: 'cormI' }),
   T(Si(221, 0), Si(223, -.2), 'FOUR WARS', { x: 960, y: 430, size: 90, glow: .6 }), T(Si(222, 0), Si(223, -.2), 'TWO NUCLEAR ARMIES', { x: 960, y: 560, size: 80, glow: .6, color: '#FFB27A' }),
   T(Si(223, 0), DUR + 1, 'ONE LINE', { x: 960, y: 500, size: 180, glow: 1.2, color: '#FFE3A0', scale: [1.25, 1], track: [.5, .14] })]);
sfx('hit', Si(221), .8); sfx('hit', Si(222), .8); sfx('thud', Si(223), 1); sfx('shimmer', Si(223, .3), .8);
