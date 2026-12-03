# Satisfying #09: the ball tournament (direction sheet, 3 Dec 2026)

8 coloured balls, a knockout bracket. Each match: two balls bounce inside a rotating ring with one gap; the first ball out wins.
4 rings → 2 → 1. Deterministic (`lib/tourneysim.js`, seeds from `tools/sim_tourney.js`). No title while it plays.

**Score (satisfying skill, 0-2 each): 21/24.** Frame-0 motion 2 · question (who wins? the bracket is visible) 2 · one escalating rule
(fewer rings, bigger, faster balls) 2 · progress (8 → 1 counter + bracket lighting up) 2 · near-misses (every match; the final has 4) 2 ·
build to a peak (riser + slow motion) 2 · surprise at the peak (ring shatters, winner fills the frame) 1 · sound for every event 2 ·
slow detail beat (final escape at 0.3x) 2 · clean symmetric frame 2 · scale/awe (1 of 8) 1 · calm end + loop 1.

| part | time | camera / what appears | beat | light / colour | sound |
| --- | --- | --- | --- | --- | --- |
| Hook | 0-3 s | 4 rings in a 2x2 grid already spinning, 8 balls moving; bracket strip below; big "8" counter | start pop at 0.05 s | dark #05060A, white rings with glow, 8 saturated ball colours | a note per wall bounce (each ball has its own pitch), click on ball-ball hits |
| Rule | 3-8.3 s | the 4 quarter-finals end one by one (4.0, 4.9, 6.2, 8.0 s); each escape shatters its ring, the loser fades grey, the counter drops | each escape | winner's bracket line lights in its colour | shatter + chime |
| Semis | 8.7-15.9 s | winners fly into 2 bigger rings; 2 escapes | whoosh on the flight | same | louder notes |
| Final | 16.3-26 s | the 2 finalists fly into one big centred ring; 4 near-misses (balls skim the gap edge); riser; the escape plays at 0.3x | riser 2.4 s before; slow motion 0.7 s sim before the escape | edge sparks brighter on near-misses | tick on near-miss, boom + shatter + shimmer at the escape |
| End | 26-30 s | ring shatters, the winner floats to centre and grows; "1 OF 8 / 7 MATCHES · NO SKILL · JUST BOUNCES" | calm | bracket path lit end to end | chime, music fades |

## v2 (owner, 3 Dec: "make it more interesting and clear")
- Clarity: bigger arenas (R 225 / 240 / 385), numbered balls (1-8, same numbers on the bracket slots), short colour trails, bright gap posts so the exit is obvious.
- Interest: every wall bounce makes the ball 6% bigger (up to 2x), so the gap gets harder to hit and near-misses pile up; losers shrink and pop; the winner's colour washes the arena with a shockwave from the exit point.
- Camera: slow push-in through each round; a push toward the exit point during the final's slow motion (arena layer clipped above the bracket).
- New seeds (tools/sim_tourney.js): final 6.7 s sim, 5 near-misses, 3 in the last 2 s. Blue #6 wins.
