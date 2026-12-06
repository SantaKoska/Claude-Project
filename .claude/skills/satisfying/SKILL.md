---
name: satisfying
description: Design, direct and build "oddly satisfying" physics/visual videos for the silent channel from psychology research (curiosity gap, anticipation, uncertainty x surprise, near-misses, goal-gradient, peak-end, fluency, optimal complexity, audiovisual sync, ASMR triggers, awe, the 3-second swipe window). Use for every satisfying video, when the owner asks for a new satisfying idea, a direction sheet, a better hook or ending, or to score an idea before building it.
---

# Satisfying videos, built on research

Read `references.md` (15 findings with sources and evidence grades) once per session. Every rule below cites the finding it comes from (R1..R15). We never claim the genre is "proven to release dopamine"; we use what is actually measured.

## The 12 rules

1. **Moving from frame 0, sound by 0.3 s.** Most swipes happen in the first 3-5 s (R14). No fade-in, no title card, no still frame. The first frame already shows the arena and something in motion.
2. **Open a question, never answer it early.** Show a structure that obviously leads somewhere (rings, locks, a counter, a half-built shape) but not where (R1, R2). Moderate gap: the viewer must be able to form the question. **No title or explanation on screen while it plays** (owner rule); a short hook that names a topic without explaining is allowed for trend episodes (e.g. "THE LAST RING = DOOMSDAY").
3. **One simple rule that escalates.** Calm start, rising complexity, chaos near the end, but always readable (R10 optimal complexity, R9 fluency). Complexity should peak around 80-90% of the video.
4. **Progress you can see, accelerating.** A counter, a ring count, a bar. Speed up as the goal nears (R6 goal-gradient). Start with a little progress already done when it fits (R6 endowed progress).
5. **Near-misses.** Before the big success, let it *almost* happen 1-3 times: a ball skims the gap, a lock stops 4° short (R5). Never fake randomness in a way that lies about a result we state.
6. **Anticipation, then release.** The last 20-30% builds: a riser, slower motion or a pause, tighter framing, then the peak lands on a beat (R3).
7. **Uncertainty x surprise.** Keep the outcome uncertain to the end, and make the peak bigger or different than expected (a burst, a reveal of scale, a shape appearing) (R4).
8. **Every visual event has its sound, on the same frame.** Collisions, pops, locks, breaks (R11 pip-and-pop). Crisp, tactile, lower-pitched textured sounds; a melodic note per event turns the video into music (R12).
9. **One slow, detailed moment.** Somewhere in the middle, a slow, close, detail-rich beat (macro, slow motion) for the ASMR crowd (R12).
10. **Clean, symmetric, high contrast.** Dark background, one centred arena, one focal point, symmetry where possible, clear figure-ground (R9). Nature-like branching or mid-complexity fractals beat both empty and noisy frames (R10).
11. **Scale reveal for awe.** Pull back, or reveal a huge number, at the peak: "1 → 420", "16,384" (R13).
12. **Peak, then a calm, clean end.** The memory of the video is its peak and its end (R7): one clear peak near the end, then 2-3 s of calm resolution with the meaning revealed in plain text, and an end that flows back into frame 0 when possible so it is resumed and rewatched (R8 resumption, loop).

## The timeline template (30 s, scale to length)

| part | share | what happens | rules |
| --- | --- | --- | --- |
| Hook | 0-3 s | already moving, first sound by 0.3 s, the structure that poses the question | 1, 2, 8, 10 |
| Rule | 3-8 s | the rule becomes visible by repetition (no text) | 2, 3, 4 |
| Escalation | 8-20 s | more of it, faster, counter climbing; one slow detailed beat | 3, 4, 8, 9 |
| Near-misses + build | 20-26 s | 1-3 near-misses, a riser, tighter framing | 5, 6 |
| Peak | 26-27 s | the big moment, on a beat, bigger than expected, scale reveal | 7, 11 |
| End | 27-30 s | calm, the meaning revealed in plain text, loop seam | 12 |

## Score an idea before building (0-2 each, build only at 16+ of 24)

Frame-0 motion · clear unanswered question · one escalating rule · visible progress · near-miss possible · build to a peak · surprise at the peak · sound for every event · a slow detail beat · clean symmetric frame · scale/awe moment · calm end + loop. Write the score in the direction sheet.

## Workflow

1. Idea -> score it (above).
2. Direction sheet `growth/satis_NN_<topic>_direction.md`: per shot the camera, what appears in order, the beat, light/colour, sound. Directed, not described.
3. Build: deterministic only (seeded generators; heavy physics offline in node like `tools/sim_squeeze.js`, analytic motion like `lib/ringsim.js`). Canvas 2D at 1080x1920, dark background, text inside the safe area (not the top 230 px, bottom 400 px, right 140 px).
4. Sound: every event pushed as an sfx (`note` with a MIDI `size`, `shatter`, `thud`, `click`, `boom`, `riser`), music style `rise` with a curve that peaks at the climax. `python3 tools/audio.py <page>`.
5. Stills at hook / middle / near-miss / peak / end; check the frame-0 test and the safe area; render (`node tools/render.js <page> 30 4`), check the glitch line, mix, mux, check about -10 LUFS.
6. Deliver with a YouTube Shorts title + description (hashtags) and an Instagram caption with exactly 5 hashtags, each in its own code block (owner rule). Curiosity titles that do not give the ending away.

## Existing videos (what each one teaches)
- #01 24 rings (escape, melodic bounces), #02 bell curve (a shape appears), #03 one seed (growth, peak-end), #04 the squeeze (escalating rule, pressure, burst), Doomsday countdown (trend hook, daily series), #06 the lock (near-misses), #07 the fold (fractal + awe), #08 red vs blue (side-taking, lead changes), #09 ball tournament (bracket progress, near-misses, slow-motion final escape), #10 Ball Duel (characters with faces, hearts bars, items, seed-searched comeback; owner's 55K reference format, repeatable as a series), #11 Ball Duel #2 The Shield vs The Mask (hero vs villain with original characters; never Marvel/DC names or look-alikes).
