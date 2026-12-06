// Seed search for satis10 (Ball Duel): a long, close fight with a real comeback.
// Wants: ends in 23-27 s, 4+ lead changes, the winner fell to 1 heart and wins with 1-3 left, the last blow is a dart or spikes.
// Usage: node tools/sim_duel.js [count]
const D = require('../lib/duelsim.js'), want = +(process.argv[2] || 5), found = [];
// optional: OPTS='{"throws":[5,3],"ricochet":[0,2]}' WINNER=1 node tools/sim_duel.js
const OPTS = JSON.parse(process.env.OPTS || '{}'), WANTW = process.env.WINNER === undefined ? -1 : +process.env.WINNER;
for (let k = 1; k < 400000 && found.length < want; k++) { const seed = (k * 48271) % 2147483646 + 1, R = D.duel(seed, 34, OPTS);
  if (R.end === null || (WANTW >= 0 && R.winner !== WANTW) || R.end < 23 || R.end > 27 || R.changes < 4 || R.minHp !== 1 || R.finalHp > 3) continue;
  if (!['dart', 'spike'].includes(R.lastBlow.kind)) continue;
  const picks = R.ev.filter(e => e.type === 'pick').length, dmg = R.ev.filter(e => e.type === 'dmg').length;
  found.push({ seed, end: +R.end.toFixed(2), winner: R.winner, changes: R.changes, finalHp: R.finalHp, last: R.lastBlow.kind, picks, dmg }); }
console.log(found);
