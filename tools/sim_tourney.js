// Seed search for satis09 (ball tournament): finds one seed per match slot whose escape time lands in its window.
// Usage: node tools/sim_tourney.js   -> prints the SEEDS line to paste into satis09.html
const T = require('../lib/tourneysim.js');
const want = [ // quarter-finals (staggered finishes), semis, final
  { lo: 4.8, hi: 5.8 }, { lo: 7.6, hi: 8.3 }, { lo: 3.0, hi: 4.2 }, { lo: 6.2, hi: 7.2 },
  { lo: 3.0, hi: 4.3 }, { lo: 5.0, hi: 6.2 },
  { lo: 5.8, hi: 7.0, final: true }];
const used = new Set(), out = [];
want.forEach((w, slot) => {
  for (let k = 1; k < 200000; k++) { const seed = (k * 7919 + slot * 104729) % 2147483646 + 1; if (used.has(seed)) continue;
    const M = T.match(seed, 10); if (M.tw === null || M.tw < w.lo || M.tw > w.hi) continue;
    const hits = M.ev.filter(e => e.type === 'hit').length;
    if (w.final ? (M.near.length < 4 || M.nearLast2 < 2 || hits < 3) : (M.near.length < 1)) continue;
    if (slot === 6 && out.slice(4, 6).every(o => o.win === M.win)) { /* fine either way */ }
    used.add(seed); out.push({ seed, tw: +M.tw.toFixed(2), win: M.win, near: M.near.length, last2: M.nearLast2, hits }); break; }
});
console.log(out); console.log('SEEDS = ' + JSON.stringify(out.map(o => o.seed)));
