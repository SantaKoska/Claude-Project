# Satisfying #10: Ball Duel (direction sheet, 4 Dec 2026)

Owner shared a reference ("Bouncing Ball Duel - Guns and Shields", 55K likes): two balls with faces, a hearts bar each, power-ups.
Our own version: red vs blue, 10 hearts each, our own items (no guns), faces that react, and a seed-searched comeback.
Deterministic: `lib/duelsim.js` + `tools/sim_duel.js` (wants 23-27 s, 4+ lead changes, winner falls to 1 heart, last blow by darts or spikes). Seed 114547084.
No call to action anywhere (the reference has a "Like and follow and comment" banner; we never do that).

**Score (satisfying skill): 22/24.** Frame-0 motion 2 · question (who wins?) 2 · escalating rule (items stack up, hearts drain) 2 · progress (hearts bars) 2 ·
near-misses (7 lead changes, both on 1-2 hearts) 2 · build (heartbeat at 1 heart, riser, slow motion) 2 · surprise (last-second spikes) 2 · sound per event 2 ·
slow detail beat (final blow at 0.3x) 2 · clean symmetric frame 2 · scale/awe 1 · calm end + loop 1.

Items: SPIKE 3.5 s (contact deals 2, takes 0) · SHIELD blocks the next 2 hits · HEART +1 · BOLT 3 s 1.6x speed · DART fires 5 darts (1 each). Plain contact: the ball driving in deals 1.

| part | time | what happens | sound |
| --- | --- | --- | --- |
| Hook | 0-3 s | both balls already moving, hearts bars full, first item pops in | start hit, ticks on walls |
| Rule | 3-9 s | bumps cost hearts, red takes darts and hits blue 4 times, lead flips | hit/pop per heart, click per dart |
| Escalation | 9-18 s | blue spikes (-2, -2), bolts on both sides, lead flips 4 more times | shatter on spike hits, zip on bolt |
| Build | 18-24 s | red at 2, heals, blue darts, red on 1 heart (heartbeat), red grabs spikes | heartbeat, riser |
| Peak | 24.3 s sim (25.5 s real) | red's spikes hit blue's last 2 hearts in 0.3x slow motion, camera pushes in, flash | boom, shimmer |
| End | 25.5-29.7 s | blue X eyes and pops, red floats to centre and grows, "RED WINS / WITH 1 HEART LEFT" | pop, chime |

Series idea: the same two balls return (Duel #2, #3 with new items) so viewers keep their side.
