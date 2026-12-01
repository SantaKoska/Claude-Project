# "STICK MAN": the silent series (owner named it, 30 Nov 2026)

No voice, any language: stick-figure animations about money, goals, habits and how to think. Text is only numbers and a few simple English words. Built fully in code (no MP3 needed), so an episode can ship any day.

## Format rules
- 15-30 s, 9:16, **seamless loop** (last frame = first frame; check with a pixel diff), motion from frame 1.
- Our own stick figures (round white head, thick black lines, faces that smile / slump), one idea per episode, split screen or one scene.
- Facts only: every number is real math or sourced (e.g. 1.01^365 = 37.8). No promises, no financial advice, no calls to action.
- Music bed (bright, ~100-110 BPM) + an sfx on every action, mastered about -10 LUFS (tools/audio.py runs without a voice when build/<stem>/voice_cut.wav is missing).
- Safe zones as always (top 230, bottom 400, right 140). Brand pill "STICK MAN · NN".
- Checks: stride (0), loop diff (0 px), glitch check line.

## Episodes
1. **1% better vs 1% worse** (silent01.html, out/stick_man_01_one_percent.mp4, done)
1b. **The raise trap** (silent02.html, out/stick_man_02_raise_trap.mp4, done): corporate; same salary 50,000/month, +10% a year for 5 years; one spends every raise (new phone, bag, headphones, watch), one saves it (jar fills): 0 vs 663,060 (12 x (5,000 + 10,500 + 16,550 + 23,205)). "SAME SALARY. DIFFERENT HABIT."
1c. **After 5 PM** (silent03.html, out/stick_man_03_after_5pm.mp4, done): same 2 free hours after work; sofa + phone vs desk + lamp + books; 730 h ≈ 30 full days vs ≈ 18 work weeks. "SAME 2 HOURS. DIFFERENT YEAR."
1d. **Start small** (silent04.html, out/stick_man_04_start_small.mp4, done): artistic, cinematic; 25 dominoes each 1.5x (Whitehead 1983), 1 cm -> 168 m; macro shot of a giant stick finger -> city at sunrise; silhouette watching; "START SMALL."; new `rise` soundtrack (piano + pad + pulse building to a hit on the fall) and size-dependent domino clacks.
1e. **The 5%** (silent05.html, out/stick_man_05_the_5_percent.mp4, done): emotional life story in 30 s (baby, first steps, bicycle, birthday, graduation, leaving at 18, city years while the parents age, the 95% reveal, coming home, the hug); 100-dot grid; loop = the son holding his own baby. Hookscore 83 (our best).
1f. **The iceberg** (silent06.html, out/stick_man_06_iceberg.mp4, done): champion with a trophy on the tip; the camera dives into the ice (late nights, the boulder, NO stamps, practice reps, doubt, day 1); pull back "YOU ONLY SEE 10%"; rise back = loop. Hookscore 80.8.: DAY counter 0 -> 365, stairs up vs down, ×37.8 vs ×0.03, "TINY HABITS. HUGE GAP.", rewind loop.
2. **₹100 a day**: one stick man spends ₹100 a day (tea, snacks), the other saves it; counter shows ₹36,500 a year, then 10 years with and without growth (state the assumed rate on screen, e.g. "@ 8% a year · EXAMPLE").
3. **The 2-minute rule**: a figure that waits for motivation vs one that starts for 2 minutes; progress bars.
4. **Compounding snowball**: a snowball rolling downhill, doubling every few beats (1, 2, 4 ... 1,024 in 10 doublings).
5. **Goals vs systems**: two figures and a mountain; one stares at the peak, one counts steps.
6. **The marshmallow wait**: one now vs two later (keep the claim to the choice, not the study's disputed results).
7. **Focus**: a phone pulling a figure off a path; minutes lost per day as a counter (sourced screen-time figure).
8. **Emergency fund**: a figure with 0 vs 6 months of savings when a "storm" (a big bill) hits.

## Growth
- Titles: short English + numbers ("1% better every day for a year"), keyword first; no hashtags in the title on YouTube.
- Hashtags (5): #StickMan #Motivation #Habits #SelfImprovement #Shorts (swap one for the topic: #MoneyTips #Compounding).
- Post as an extra Shorts slot; measure replays/loop rate and views from outside India after 24 h / 7 d.

## More corporate ideas (owner asked for corporate)
- Meetings vs deep work: hours in a week (40) as blocks; show one person's calendar filling with meetings (use a sourced survey figure on screen, or keep it as an example).
- Learning 1 hour a day after work = 365 hours a year ≈ 9 full work weeks (365 ÷ 40).
- The 5 PM scroll: 2 hours a day on the phone = 730 hours a year ≈ 30 days (pure math).
- Two job offers: higher salary vs shorter commute (hours per year on the road: example numbers).
- Loop rule learned on #02: every periodic motion (breathing, screen flicker, typing) must have a period that divides the episode length, or the loop pops (check the 0 px diff).
- Owner (1 Dec 2026): be more creative and artistic, and always a real background soundtrack: use `music.style: "rise"` (tools/audio.py) with a `curve` that follows the story and `climax` on the big moment.
- Every episode: virality hook check + yt-package title lint; for silent videos the hook is the first-frame visual question, not a spoken line.

## The subscriber formula (1 Dec 2026)
Facts get views; emotion gets shares and follows. Best Stick Man episodes: a universal feeling (parents, time, money, work), a whole life or year compressed into 25-30 s, one surprising number as the twist, a one-line takeaway, and a loop that means something (the end becomes the start). Keep the numbers honest (state the example on screen) and no platform CTAs.
