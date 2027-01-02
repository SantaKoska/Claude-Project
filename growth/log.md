# Performance log

Numbers from the owner's Instagram and YouTube insights. Add a row after every post; read this before writing the next script.

| video | date | platform | views | skip rate | share | like | save | notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Table tennis (ping-pong diplomacy) | Nov 2026 | Instagram | 1.6k in first hour | ? | ? | ? | ? | Best so far. Bright, saturated frame; a person mid-action from frame 1 ("ഒരു പയ്യൻ ബസ് മാറിക്കയറി"); 46.7 s |
| GTA started as a police game | 18 Nov 2026 | IG 146 + FB 1,141 = 1,287 | 1,287 | **61.0% (higher)** | 0.0% (lower) | 4.1% (lower) | **0.8% (higher)** | Opened on the topic name ("GTA ആദ്യം ഒരു പോലീസ് ഗെയിം... നിങ്ങൾക്കറിയാമോ?"), dark night grade, small caption, 56 s |
| GTA started as a police game | 18 Nov 2026 | YouTube Shorts | 879 | | | 10 likes | | Title paste didn't show in owner view; check Edit |

## What the GTA numbers say

- **Skip rate 61% is the problem.** Most people swiped in the first 2-3 seconds, before the story started. Reach is ranked on this first.
- **Save rate is above typical.** People who stayed found it worth keeping, so the content is fine; the opening loses them.
- **Shares 0.** Nothing in it that a Malayali would send to a friend: no Kerala/Mallu angle, no "you won't believe this" moment for the group chat.
- **Facebook gave 8x the Instagram views.** Cross-posting to Facebook is worth keeping on.

## Rules taken from it (applied in `story-script` and the build)

1. Never open on the topic name or a "did you know" question. Open on a person or a moment.
2. First frame: bright, high contrast, something moving, and a big hook line on screen from frame 0 to about 3 s. No fade from black, no dark empty frame, no caption gaps in the first 3 s.
3. Keep it 35-45 s. 56 s is too long for a cold audience.
4. Give every script one share reason: a Kerala/India link, or a moment people want to show a friend. (Still no CTA lines.)

## Tools learned (20 Nov 2026)

- **Speech-to-text works offline here**: Whisper base.en as ONNX via `sherpa-onnx` (pip) with the model from the k2-fsa/sherpa-onnx GitHub releases (Hugging Face is blocked). Use it to confirm a voice MP3 matches the script before syncing.
- `tools/sync.py` now takes `"say"` (how numbers are spoken, so "603 km/h." is weighed like "six hundred and three kilometres an hour") and per-sentence `"holdAfter"` (a deliberate silence beat before the twist).
- The English maglev voice ran 68.7 s raw; tempo 1.1 + tightened pauses brought it to 59 s. For 35-45 s, English scripts need ~95 words at Roger's laid-back pace, not 125.

## Render lesson: shaking shot from overlapping camera moves (maglev, 20 Nov 2026)
- Symptom: in the maglev coils front shot every third frame jumped sideways (looked like shaking).
- Cause: a camera move (`m3`) ran past the next camera set (`c3`) inside the same scene. The render splits frames across 3 workers that each skip ahead 3 frames, so one worker landed on the old move's value.
- Fix: `c3` now shortens any earlier camera move so it ends before the set (`tl.recent()` gives the tween; `tl.to` returns the timeline, not the tween).
- Check before every full render: seek the page in the 3-worker pattern and compare the state against sequential seeking (scratchpad `stride_all.js`); any mismatch means a frame will jitter.

## Build lessons: Roadster thrusters reel (20 Nov 2026)
- Owner's direction: not many different shots; one set, one event, seen from several angles. Built as one hangar (car pad, loop ramp, five clay vehicles, hero tank) and every scene is a camera move inside it.
- Lofted bodies: check the triangle winding (a flipped index order shows the inside of the shell and looks like a hollow trough). Canvas textures are flipped (canvas y = (1 - v) * h).
- Cut-away wheel arches: discard fragments in object space inside each arch circle, then close the hole with a dark half-cylinder liner.
- A camera roll must be reset on every cut (c3 now defaults roll to 0), or it tilts every later shot.
- Macro shots need a near plane close to the camera (near = distance × 0.06).
- Cold-gas jets on a pale set: white mist disappears; a cyan-tinted plume that darkens along its length reads clearly. Keep the cone narrow (about 0.2 m at 1.6 m) or a close camera ends up inside it.
- Anything parented to a hidden group disappears with it (the jets lived in the car's insides group).
- In a 9:16 frame the horizontal field of view is only about 56 % of the vertical one: aim the target at the object itself, not beside it.

## Build lessons: gold price reel (21 Nov 2026)
- Economics topics still get one physical set: a jeweller's counter where a brass scale carries the story (each cause drops onto the right pan, the gold pan rises). A metaphor the viewer can watch beats a slideshow of charts.
- Malayalam voice check without ASR: if the coarse speech islands (−40 dB, 0.25 s gaps) count exactly the script's phrases, the take matches line by line. 57.2 s raw -> 45.9 s at tempo 1.17 with tight gaps.
- In 9:16 a wide object (a scale beam) only fits from a 3/4 angle (about 45-55° off its axis); straight-on the pans fall outside the frame.
- Polished floors and clearcoat walls catch the key light as a white hot spot that blooms; roughness .34 on marble and a matte walnut wall fixed it.
- Caption pages overlapped for a few frames: fade the old page out before the next phrase's first word (next start − 0.22 s).
- A sound effect name must be in SFX_GAIN in tools/audio.py, or the mix fails after hours of rendering (the Roadster build lost its mix step this way).

## Build lessons: 1983 cricket reel (22 Nov 2026)
- History stories also work as one physical set: a 1983 board president's desk where every beat is an object (pass + rubber stamp, wall scoreboard, ball arcing into the cup, desk globe, cash box, microphone, envelopes, coin-stack chart). No faces of real people needed.
- A desk globe with real coastlines: world-atlas 2.0.2 (Natural Earth, public domain) converted once to `lib/maps/world50.js`; highlight countries with a second transparent sphere (an emissive map on the base sphere washed out under tone mapping).
- InstancedMesh whose count starts at 0 gets an empty bounding sphere and is culled forever: set `frustumCulled = false` for growing stacks.
- Cream walls + paper under a strong key light blow out: key 13 (not 22), bloom .035, darker paper (#E6D8BC), exposure .92-.95.
- Overlapping flat objects (envelopes) only read when the top one is fully visible: cascade them, don't fan them.
- In 9:16 a row of objects (coin stacks, scoreboard) needs a high 3/4 view along the row, or only one fits across.

## Build lessons: 1950 football reel (22 Nov 2026)
- English voice (Roger): 104 words ran 51.9 s raw; tempo 1.1 + tight gaps gave 43.1 s. Offline Whisper (sherpa-onnx) confirmed the take word for word before syncing.
- The barefoot myth works as the twist: set up "the story everyone tells" with an object (the boots), hold the silence, then remove the object.
- A period football reads as real when built as a cube-sphere (BoxGeometry spherified) with three strips per face and the radius pushed in along strip seams; alternate the strip direction per face.
- Owner feedback: procedural boots and the period 18-panel ball "don't look like boots or football". Viewers recognise an object by its familiar silhouette, not period accuracy: the panelled ball and a real scanned shoe with studs fixed it. For any everyday object with a complex shape (shoes, hands, food), use a licensed scan (Khronos glTF-Sample-Assets, CC0/CC BY) before building it in code, and show the owner a still before the 2-hour render.
- GLB on a file:// page: fetch() is refused; load the bytes with XMLHttpRequest and GLTFLoader.parseAsync. The vendored three needed GLTFLoader.js + SkeletonUtils.js from three@0.186.0.
- A row of name blocks in 9:16: shoot along the row from its front-left end (about 40° off its axis), not straight on.
- Metallic brass plates with an emissive glow bloom into an unreadable blob; use a less metallic plate (metalness .35) and a small glow.

## Build lessons: Kerala Yatra EP 1 (23 Nov 2026)
- A series needs its own engine: `lib/yatra.js` + `tools/yatra_data.py` + `tools/yatra_photos.py` make every later district mostly data (stops, photos, voice).
- Real satellite imagery works and looks premium: NASA Blue Marble (GIBS) for the globe and India, Sentinel-2 cloudless 2016 (EOX, CC BY 4.0) for Kerala down to the city. Grade it up (brightness 1.18, contrast 1.18, saturation 1.45) or it looks dull.
- Draw lines, pins and the marker as SVG projected through the three.js camera each frame: crisp at every zoom, and easy to style like a maps app.
- Wikimedia Commons rate-limits scripts hard (about 600 KB/min); use the API's own thumbnail URL and pace downloads, or it fails with 400/429.

## Build lessons: Avengers: Doomsday reel (23 Nov 2026)
- Owner: premium and dark, not overlit; show the real logos and photos. A dark cinema hall lit only by its screen gives that mood for any film/entertainment story, and the screen carries the real images.
- A 16:9 screen inside a 9:16 reel shows only its middle: compose screen images for the middle 44% (logos sized to it, portrait photos at full height on a blurred backdrop, stacked numbers).
- Stepped seat rows: put every camera at eye height for its row (row floor + 1.15 m), or the camera ends up inside the seats and the frame goes black.
- Wikimedia Commons has many film logos as public-domain text logos and CC photos of actors at Comic-Con (Gage Skidmore); `tools/commons_fetch.py` fetches named files with credits.

## Build lessons: Nvidia / Jensen Huang reel (24 Nov 2026)
- A business/news story also works as one physical set: a keynote stage with an LED wall (real logo + photos), a hero object on a plinth (the GPU, with a real exploded anatomy) and a 3D "data object" (a glass column filled to the market value) that rises and drains on the beats.
- Malayalam script read by Roger (English voice): 95 words ran 71 s raw; tempo 1.2 + tight gaps gave 52.3 s. For 35-45 s with this voice, write about 75 Malayalam words.
- An LED wall seen from a 9:16 close camera shows only ~30% of its width; compose wall text and logos for that column, and shift text (ox) when the camera looks off-centre at another object.
- Labels clamped at the frame edge collapse onto each other: frame the exploded object so all label anchors sit between y 300 and 1150 (aim the camera lower than the object's centre).
- Pick Commons photos with no burned-in captions (one H100 photo carried a Chinese price overlay).

## Kerala Yatra: owner feedback (24 Nov 2026)
- Every episode needs the space intro (Earth -> India -> Kerala -> 14 districts), not just EP 1. EP 2 skipped it and the owner asked for it back: a series needs the same opening every time so a new viewer knows what the series is. Fixed intro voice is in the kerala-yatra skill; budget about 12 s for it.

## Topic choice: owner feedback (24 Nov 2026)
- Owner rejected a serious geopolitics topic (Strait of Hormuz and India's LPG): "people won't get interested". For news reels, pick the story people are already talking about and feel good or amazed by (a record, a person, a big launch), not a worrying policy story, even if it touches their kitchen. Offer 3-4 fresh topics and let the owner pick before writing.

## Owner feedback: Sooryavanshi reel (25 Nov 2026)
- The first cut used only the 3D farm and stadium, with no real photos. The owner: "this is not the same approach... we didn't use the real life photos". Since Doomsday and Nvidia, every explainer about a real person or event needs real photos inside the 3D set (a screen in the world carries them) plus photo cards at the beats that name a person or place, with credits on screen. Check this before rendering: does the person's real face appear in the first 5 s?
- Sources for real people: Wikimedia Commons (PMO India / PIB photos are GODL-India; Gage Skidmore and similar CC BY-SA). The Commons search API rate-limits after 1-2 queries; pace searches about 20 s apart.
- Owner, same day: "put a person, an animated 2D figure holding a bat, with Sooryavanshi's face, hitting the sixes". Built `lib/batter2d.js`: a 2.5D batter (India kit, pads, gloves, willow bat, IK arms, swing blur, ball in and out, celebrate pose) whose head is a cut-out of his real photo (feathered polygon mask with PIL, head 1.3x so the face reads at reel size). For sports/people stories, the hero doing the key action with their real face beats a static photo.

## New series: "ഒരു രൂപയുടെ കണക്ക്" (split series), owner, 25 Nov 2026
- Owner wanted business/money content like brandology.io (Malayalam business breakdowns, 80K-736K views), but not a copy. Agreed format: split the price of an everyday thing into its real costs, shown as a real 3D object coming apart into labelled layers while a coin stack shrinks to the seller's profit. Our strengths (real 3D anatomy + hook/twist) instead of their flat illustrations.
- Rules: one example business, our own calculation from sourced prices, every input in the script file, "EXAMPLE · APPROX." on screen, no advice or income promises. Ends with what the seller really keeps and the break-even volume.
- Their channel works because every cover looks the same (grid background, big title on a highlight bar). Give the split series one fixed cover style of our own.
- 26 Nov 2026: split EP1 built in the owner's chosen look (the clean business-breakdown pattern from the screenshots: white tile wall, lime title bars, navy cards and pills, navy caption box). Malayalam fonts Anek Malayalam + Baloo Chettan 2 (OFL, via npm fontsource; GitHub raw is blocked). Voice 76.4 s raw -> 68.5 s after pause tightening. Watch retention at 30 s and 50 s to decide whether the next split goes to 90 s.
- 27 Nov 2026: owner proposed a 4th series, multi-part mystery stories with cliffhangers (plan in growth/mystery_series_plan.md). Measure Part 2 views / Part 1 views and follows per reel; the online growth numbers for series are anecdotes.
- 28 Nov 2026: installed `virality` (Jakeschincariol/master-skills) and yt-retention / yt-package / yt-seo / yt-audit / yt-edit (Jakeschincariol/youtube-agent-skill), MIT, stdlib-only, no network. House rules win (their "comment a keyword" CTA step is skipped). First hookscore run on our English caption hooks: ticket 52-58, AI kid 47, Mary Celeste 41 ("payoff MISSING"); lead with the concrete number or the eerie specific.
- 28 Nov 2026 (owner): 175 followers. Doomsday ~36k views, gold ~32k views, tea split ~6k likes in day one. Hookscore rates those winners only 44-48 (built for English creator hooks), so our own data (mass Kerala interest + a number in frame 1 + a question everyone has) decides; hookscore is a check. Standing rule: growth checklist on every video (growth/growth_playbook.md).
- 28 Nov 2026: Mary Celeste Part 3 is the first reel narrated by OmniVoice (male, low pitch, CPU, ~10x real time). Lesson: generate one clip PER PHRASE with clean 0.4/0.7 s gaps (paragraph clips made sync misalign long sentences); then tools/sync.py finds every phrase exactly. 75.3 s, -10.7 LUFS, stride 0 mismatches.
- 28 Nov 2026 (owner): phrase-by-phrase OmniVoice sounded "like each word said separately"; rejected. Rule now: one clip per full sentence, num_step 64, speed 0.92. A cloned real Malayalam voice (owner's clip) is the next quality step.

- 28 Nov 2026 (Mary Celeste P2 v2, one-take voice): tools/sync.py can mis-assign islands when a phrase has an internal pause ("പിന്നെ, ... ഒരു വാളിൽ ഒരു കറ.") and a later phrase pair runs together; the count still matches, so check each phrase's duration against its text length (~15-20 chars/s) and fix by hand from the energy profile. Never put a `//` comment inside a one-line statement (it ate the clouds loop in mc1-3; caught because the page failed to load).
- 29 Nov 2026: OmniVoice dropped for good (flat, ignores full stops, artificial next to ElevenLabs). Part 2 v2 voiced by the owner in ElevenLabs "Roger - Laid-Back Casual Resonant" (stability 50, similarity 75, v4).
- 29 Nov 2026, render glitch root cause: Chromium (swiftshader) sometimes skipped repainting part of a big blur-filtered SVG after a seek, so a sharp-edged patch of an earlier scene (barrels) stayed in later frames. Deterministic, depends on the frame history, invisible to the stride check. Real cause: GPU rasterization under SwiftShader left unfinished/stale tiles in ~1 of 3 frames (black boxes, patches of earlier scenes), in every reel rendered so far. Fixed by rastering on the CPU (--disable-gpu-rasterization --disable-zero-copy --run-all-compositor-stages-before-draw) in tools/render.js and tools/shots.js: 0 bad frames, ~2x faster, WebGL/three.js still fine. tools/glitchscan.py now runs after every render and lists any flagged frame.
- 29 Nov 2026 (split EP3, lottery): glitchscan flags fast full-screen slides as glitches (flat navy cards move as blocks). render.js now re-shoots each flagged frame on a fresh page and replaces it only if it differs: EP3 had 42 flags, 0 real. Contact sheets can fake "doubled text" when a sliding card crosses a tile edge; pad tiles apart before judging. Disk filled at 100% mid-render (old build/*/frames, ~15 GB): delete finished reels' frames after delivery.
- 1 Dec 2026 (owner): most VIEWS = gold + Avengers: Doomsday (trending mass topics); most LIKES + SUBSCRIBERS = the tea split (a useful series). Strategy: split episodes on the biggest mass/trending topics (Doomsday ₹100 crore club = EP4, gold = EP5), Shorts focus = shorter (35-45 s), a hook scored 70+ in frame 1, 3 posts a day incl. a silent Stick Man for global reach, Related-video links between series parts.
- 2 Dec 2026 (STICK MAN #07): rig v2 = IK arms/legs (two-bone), curved limb strokes, blinking eyes, eyebrows (worried/angry), mouth shapes (smile/frown/open), sweat drop, squash & stretch on landing, camera push-in + shake on the big moment. Owner asked for "top class" animation to grow a new channel from zero. Hook "Quit at -1°C and you'll never see the ice melt." scored 87 (best yet). Watch out: two-bone IK near full arm stretch is very sensitive to float rounding.

## 2 Dec 2026: Stick Man #08, first video in the new format
- Format: recurring character "Stick" (hair tuft), boss (mustache, red tie), colleague (glasses); comic bubbles of at most 4 words, one at a time; 13 cuts in 21 s; frame 0 mid-scene with the bubble already up; seamless loop (same scene next day).
- New in tools/audio.py: `music.style: "comic"` with sections (bouncy / drag / chase / dream / none) and sfx scratch, boing, alarm, zip, ghost, gulp.
- A seamless loop can be rotated with ffmpeg trim+concat to make a second opening for free (#08b starts at 9.45 s). Test openings this way.
- Periodic motion (breathing, blinks, clock second hand) must divide DUR (21 s: periods 3 s and 3.5 s; second hand 360/21 per tick).

## 2 Dec 2026: new silent SIM series on info.inmalayalam (SIM 01 clay pot vs steel bottle)
- Trigger: the owner shared AeroJAX's "AC only vs door fanning" reel (106K likes, 18K saves). Pattern: an everyday argument, two sides simulated at once, a live graph, a surprise in the data, no voice.
- Our version: real 3D cutaway (lib/claypot3d.js: clipping plane, thermal water section shader, sweat beads, vapour, a macro of the clay pores), Malayalam + English labels, our own model labelled "SIMPLIFIED MODEL" with sources in growth/sim_01_claypot_script.md.
- Twist that comes from the physics, not a narrator: clay cools only toward the wet-bulb temperature, so Kerala monsoon ≈ −1.4°C vs dry north India ≈ −8.6°C.
- Render cost: three.js frames at about 3.5 s each on 4 workers; a 32 s reel takes about 55 min. Run it in the background with RESUME=1 so a stopped job can continue.
- Clipping planes: per-material clipping breaks GTAO and DOF (their override materials ignore it), so the studio runs with ao:false and dof:false here.

## 2 Dec 2026: satisfying series rule (owner)
- No title or explanation on screen at the start ("ONE SEED. WATCH IT BLOOM" gives the meaning away). Curiosity first: let the viewer wonder what is happening; counters are fine; reveal the meaning only at the end (e.g. "THE BELL CURVE", "ESCAPED", "ONE SEED. 3,409 FLOWERS.").
- Direction sheet before every build (science_in_8bit's point: directed beats described).
- Satisfying formula (from codecraftedphysics, 10.3M / 4M views): one simple rule that escalates (calm start -> chaos -> payoff), live stats (counters, a balls-over-time graph), clean white arena on black, real collisions. #04 "the squeeze" uses our own rule (wall hits spawn balls while the arena shrinks). Heavy physics runs offline in node (tools/sim_squeeze.js) and the page only draws the saved frames.

## 2 Dec 2026: satisfying skill from psychology research
- New skill `.claude/skills/satisfying/` (SKILL.md + references.md, 15 graded findings): curiosity gap (Loewenstein; Kang 2009), anticipation dopamine (Salimpoor 2011), uncertainty x surprise (Cheung 2019), near-misses (Clark 2009), goal-gradient (Kivetz 2006), peak-end (Kahneman 1993), resumption not Zeigarnik (Ghibellini & Meier 2025), fluency (Reber 2004), optimal complexity / fractals (Berlyne; Taylor), pip-and-pop AV sync, ASMR triggers (Barratt & Davis 2015; Poerio 2018), awe (Keltner & Haidt 2003), swipe window (Dashlet: 29% swipe in first ~3 s).
- No peer-reviewed study of the "oddly satisfying" genre itself exists; dopamine claims about it are unverified. We apply adjacent findings by analogy.
- First videos built from it: #06 the lock (near-misses), #07 the fold (dragon curve, awe). Report page: growth/satisfying_research.html (also published as an artifact).

## 3 Dec 2026: info channel stats (owner screenshots, YouTube Shorts)
| short | age | views | last 48 h | likes | subs | shares |
| --- | --- | --- | --- | --- | --- | --- |
| ₹15 chai split (EP1) | 5 d | 53,725 | +19,000 | 630 | +210 | 165 |
| Gold price falling (news) | 10 d | 42,656 | +1,351 | 144 | +34 | 41 |
| Avengers Doomsday booking (news) | 8 d | 37,212 | +1,803 | 885 | +39 | 10 |
| Lottery ₹50 split (EP3) | 2 d | 20,919 | +19,630 | 75 | +23 | 32 |
- Splits win on growth: tea alone brought more subscribers (210) than the other three together (96), and both splits are still accelerating (+19k in 48 h each), while the news shorts have flattened (≈ +1.5k).
- Shares predict subscribers, likes do not: tea 165 shares -> 210 subs; Doomsday 885 likes but 10 shares -> 39 subs.
- Audiences: splits 25-44; gold 45-64 (money/price topics pull older viewers); Doomsday 18-34.
- Decision: make the split series the main 7:30 PM show (daily); news only when it is huge; prefer "where your ₹X goes" topics with a tax or hidden-cost twist (lottery 40% GST pattern) because they get shared.

## 6 Dec 2026: Kerala Yatra EP10 voiced with Google Gemini TTS (AI Studio web UI)
- ElevenLabs free trial ended; the owner generated EP10's narration in Google AI Studio (Gemini Flash TTS) from the script's paste block and sent the WAV (99.9 s, 24 kHz).
- It paused cleanly at full stops and "...", read the numbers as written words correctly and did not read the style prompt aloud. Energy-island sync worked first time: all 33 phrases at 11-21 chars/s, no hand fixes needed.
- Licence: commercial use is fine on the paid API tier; free-tier terms are unclear, so check before monetising. Disclose AI voice on YouTube ("altered or synthetic content").
- Next: compare its 24 h / 7 d retention with the ElevenLabs Yatra episodes (EP8, EP9) before choosing it for good.
- Split EP7 (LPG) also used the Gemini voice (6 Dec). Gemini reads short lines very fast (25-31 chars/s on "ഒരു ഗ്യാസ് സിലിണ്ടർ.", "ബാക്കി ആര് കൊടുക്കുന്നു?"); the islands still matched the full stops, so no re-timing. Its quieter master needed a two-pass loudnorm (I -10, TP -1.5) after AAC: a plain +1 dB limiter overshot to +1.6 dBTP.

## 6 Dec 2026: first long-form video (Parashurama, 16:9, 5:53, English)
- Owner loved the depth-parallax painting preview ("they should see the God"): public-domain paintings + depth maps + god rays + embers + gold Cinzel titles read as cinematic, no AI images needed.
- Render speed: one browser per worker (`SEPARATE=1` in tools/render.js) is ~8x faster for heavy WebGL pages; MSAA render targets are very slow on SwiftShader.
- Disk: 1080p frames are ~0.4 MB each (10.6k frames ≈ 4.4 GB). Delete frames of delivered videos before a long render.
- Gemini voice reads some clauses in one breath; check every phrase against its length (fixed 21 of 132 by hand from the islands, `FIX` in tools/long01_build.py).
- 7 Dec 2026 (owner): the tea (₹15) and lottery (₹50) splits are our top-viewed videos; make more of the same kind. What they share: a cheap thing bought every day in Kerala, a small local seller we can picture (the chaya kada, the lottery seller), a hidden cut (milk/sugar/gas; 40% GST), and a "how many must he sell" payoff. Next topics in that mould: porotta, private bus ₹10 fare, tender coconut, parippu vada / pazhampori, auto minimum fare.
- 7 Dec 2026 (owner): keep the split look and pattern exactly, but refine it a little every episode ("same pattern, same everything, a little more"). Each new split carries over everything from the last and adds 2-3 visible upgrades; list them in the episode's script file under "Refinements this episode". EP10 (pazhampori) plan: (1) the hero object is built and fried on screen (banana sliced lengthwise, dipped in batter, sizzling in oil, lifted out golden) before it splits into layers; (2) coins physically fly from the price stack into each cost layer instead of only a number card changing; (3) living details: steam, oil bubbles, labels drawing their leader lines, a slow push-in on each new layer; sizzle sound under the frying.
- 8 Dec 2026 (owner): the hand-drawn banana and pazhampori in split EP10 "look shit": if we can't make a food or object look real, don't draw it. Use real credited photos (Wikimedia Commons, white frame, credit line) instead; Commons had a full "Pazham pori making" step series (CC BY-SA 4.0, Vis M). Flat drawings are fine only for cards, bars and coins.
- SVG <image> gotcha: tl.set(..., 0) on photo opacity was overwritten when seeking; set the initial opacity in the DOM, keep hidden photos at .001 (still painted), and preload with Image().decode() before READY.
- 9 Dec 2026 (owner): no more Malayalam captions written on screen, from the next video on, in every series. Remove the word-by-word caption block (and its dark shade) from pages copied from older episodes; keep titles, cards, chips, labels and numbers only.
- 9 Dec 2026: split EP11 (porotta) is the first reel without on-screen captions. Hook "Your ₹15 porotta: the maida in it costs only ₹3" scored 84.4, our best split hook (price + one tiny surprising part, like the tea and pazhampori hooks). Tender coconut was dropped: per-nut farm-gate prices for late 2026 couldn't be sourced.

## 9 Dec 2026: Long 02 (India-Pakistan) build notes
- Gemini voice reads several clauses in one breath, so sync.py's island matching mis-assigned many phrases. tools/align_dp.py (dynamic programming over real silences plus virtual split points inside long islands, with rate and swallowed-silence costs) fixed all but 3 slow, dramatic phrases. Use it for any long voice: `python3 tools/align_dp.py build/X/timings.json build/X/voice_cut.wav`, run after sync.
- Wikimedia rate limits on our shared egress: the API returns Retry-After of about 14-44 s (fine; batch 50 titles per call with tools/commons_batch.py), but upload.wikimedia.org wants about 605 s between files, thumbnails and originals alike. Fetch photos the day the script is written, not the day of the render.
- 1080p long render: about 0.9 s per frame on 4 workers (≈4.4 h for 9.7 min). JPEG q88 frames are about 0.2 MB each, so the whole video fits in about 3.5 GB of frames.
- Long 02 first cut went out with NO voice: sync ran on a stub page, so voice_cut.wav sat in build/stub/, and tools/audio.py silently switches to "no-voice series" mode when build/<page>/voice_cut.wav is missing. Before mixing, check `ls build/<page>/voice_cut.wav`, and after mastering, check that the narration is in the mix (envelope correlation with the voice, or just listen to 10 s). A mix that needs +20 dB of gain to master is a no-voice mix.
- Long 02 glitches: two frames (0:09.40, 9:19.20) drew the satellite map from a wrong view every time, even on a fresh page and 2 ms later, while the camera maths was smooth; it is renderer state (SwiftShader), not timing. glitchscan's re-shoot can't fix that kind. Fix used: replace the frame with the average of its two neighbours (invisible in a slow move). After every long render also run a whole-frame odd-frame scan (frame differs from both neighbours, which agree), not only the block scan.
- Disk: a 1080p long render (≈3.5 GB of frames) plus its encodes can fill the session's disk; delete intermediate video.mp4 / premaster.wav files before patch renders.
- 10 Dec 2026 (owner): split EP11 porotta (₹15, maida ≈ ₹3) got 65k views and 100 subscribers in its first 24 h, a new 24 h record (gold ~32k, Doomsday ~36k lifetime). It is also the first reel with no on-screen captions, so dropping captions did not hurt. What it confirms: the tea/lottery mould works (cheap daily Kerala food, a seller we can picture, one tiny surprising cost in the hook, best split hookscore 84.4). Keep the next splits in this mould: parippu vada, private bus ₹10 fare, auto minimum fare. Still to log: likes, saves, shares, 7 d views, retention (yt-retention).

## 10 Dec 2026: Split EP12 (₹10 private bus ticket)
- New split object: a top-down seat map (2 + 2, 40 seats) that fills orange (diesel 1-7), blue (crew 8-12), lime (owner 13). It turned the cost split into a passenger count, so the twist ("only 6 on board") is a picture, not a sentence. Reuse it for any per-trip business (auto, boat, KSRTC).
- No photo came with the voice, so the hook and callback use our own flat-vector bus on a scrolling road (wheels turn, palms and kerb parallax). It reads well. A real photo is still better for trust when the owner can send one.
- Gemini voice ran 73 s for about 125 words (the script estimated 55-60 s). Budget about 1.7 words a second for Gemini Malayalam, or cut 20 words to land near 60 s.
- Matching Malayalam words: "ടയറും" does not contain "ടയർ" (the chillu ർ changes to റ before a suffix). Match on the stem without the chillu ("ടയറ", "ലോണ").
- The disk filled mid-render (long02 frames, 5.5 GB). Delete a long video's frames as soon as it's delivered; RESUME=1 picks up where the render stopped.

## 11 Dec 2026: Kerala Yatra EP12 (Wayanad)
- First Yatra without on-screen captions; yatra11.html still had the captions block, so copying an older Yatra page means deleting it (CSS, the two divs and the captions loop).
- Commons photo search worked again today (about 2 photos a minute). A plain place word can pull the wrong place: "Pazhassi" returned Pazhassi Dam (Kannur); "Pazhassi tomb" found the memorial.
- Sentinel-2 cloudless (10 m) can't show a small lake's shape; don't promise "see the shape from space" for anything under about 1 km.
- Gemini read 135 words in 99 s for the Yatra (calm style), about 1.35 words a second.

## 11 Dec 2026: Split EP15 script (₹450 plum cake)
- First seasonal split: post 15-24 Dec. A name twist ("no plum in a plum cake", hookscore 77.8) beat the cost twists (52.0, 47.7); a surprising fact about the name works as a hook when the price is in the same line.
- Kerala plum cake shelf prices are poorly documented online (marketplace listings ₹240-450/kg, 2022 news ₹400-500); say "EXAMPLE" and keep one dated listing as the source.
- Owner (11 Dec): open seasonal splits with the moment people live ("plum cake rules the world now; everyone carries it house to house; what does it cost to make?"), and say in the voice that the numbers are our sums from online information and we don't claim they are exact. Keep that disclaimer line in future splits.
- 11 Dec 2026: Split EP15 built and rendered (92 s, -10.9 LUFS, glitch check 47 flagged / 0 real, voice correlation 0.82/0.87/0.83). Commons search was heavily rate-limited (429s for ~40 min); one metadata batch of guessed titles (tools/commons_batch.py) beat many searches. Gotcha: titleBar() makes its own <g>, so animate the returned group, not the overlay that holds it. GSAP x/y on a pill whose <g> already has a translate replaces that translate: wrap the pill in a plain <g> before sliding it.

## 12 Dec 2026: Kerala Yatra EP13 Kannur (Charon voice, made here)
- First Yatra with a voice generated in-session (Gemini Flash TTS, Charon). The "steady pace" style prompt gave 99.9 s; "unhurried" gave 132 s with 1.5 s pauses, too slow.
- Commons rate-limited us (429) for ~25 min; tools/yatra_photos.py with N=2 per stop finished in one pass once the limit lifted. Check each photo's subject: one "Muthappan" file was really a nearby Bhagavathi shrine, so stop 4 uses a single Theyyam photo.
- Render: 101.9 s, 88 MB (under GitHub's 100 MB), −10.3 LUFS, glitch check 25 flagged / 0 real, voice correlation 0.89-0.95.

## 12 Dec 2026: Split EP16 table fan vs ceiling fan (versus split)
- First "versus" split: three bars (night -> month) instead of one stacked bill; the "seller" is the electricity bill. Hook 52.2 (lower than food splits); watch whether a comparison holds like a price split.
- Gemini voice take 1 ran 101 s (25 s of pauses); the "brisk, natural pace" style gave 77 s. Checked the take by transcribing it with gemini-3-flash-preview (audio in, text out): word for word. gemini-2.5-flash returned 404 for that call and gemini-flash-latest 503.
- No real BLDC fan photo on Commons; used a plain modern ceiling fan, credited "illustrative".

## 13 Dec 2026: Kerala Yatra EP14 Kasaragod (finale, 14/14)
- Gemini TTS long takes can drift into a hiss: the 100 s take's noise floor rose from -69 dB to -42 dB after ~66 s, and sync.py then found no silences (phrases piled up). Check the floor per 10 s (5th-percentile dB) on every take; fix by regenerating only the noisy part as a separate shorter take and joining at a sentence gap (here: take 1 up to 55.85 s + a clean second-half take, 0.35 s silence). STT-check the new part.
- The finale's whole-Kerala view needs h ~34 with the camera offset south (KC[0]+.0010, KC[1]-.0025) so Kasaragod clears the top pills and Thiruvananthapuram stays above the bottom safe zone.
- Commons has no verified Thalappady (Kerala side) photo; "Talapady" results are in Karnataka, and "Chandragiri Fort" results include the Andhra Pradesh fort. Check every candidate's place; a map-only title card is better than a wrong photo (placeCard now supports zero photos).
- "Unable to capture screenshot" / screenshot timeouts mid-render = the disk is full. Delete old build/*/frames of delivered videos, drop truncated JPEGs (no FFD9 end marker), then RESUME=1.

## 13 Dec 2026 (owner): YouTube Shorts top three, lifetime
- 1. Split EP11 porotta (₹15, maida ≈ ₹3): 200k views, 200+ subscribers.
- 2. Split EP3 Kerala lottery (₹50): 88k views.
- 3. Split EP1 tea (₹15): 55k views, 200+ subscribers.
- All three are splits, and all three are things bought every day in Kerala from a seller we can picture. Two of the three are tea-shop food under ₹20. The porotta's hook had one tiny surprising part ("the maida costs only ₹3") and scored 84.4, our best split hook. It also kept growing after day 1 (65k at 24 h, 200k now).
- No Kerala Yatra episode is in the top three. The series still builds the channel's Kerala identity, but splits drive views and subscribers.
- Rule from now on: splits stay on cheap daily Kerala food and the money every Keralite spends: a tea-shop or hotel item, a fare, a ticket. The hook is the price everyone knows plus one tiny surprising cost. Off-mould topics (plum cake, fans, gold, petrol) are fine now and then but are not the core.
- Queue in this mould: parippu vada (built, photos pending); hotel meals/oonu; puttu-kadala; appam-egg curry; beef fry plate; chicken biryani; shawarma; Indian Coffee House coffee; banana chips (per kg); private bus fare (done: EP12); auto minimum fare (EP14, scripted). Each needs sourced input prices first.

## 13 Dec 2026: new series "What If?" EP1, light speed (owner: fills the 1 PM slot after Kerala Yatra)
- Owner asked for "what if" videos in the old Yatra slot. EP1: light-speed travel times to each planet (closest approach, our calculation) + what it takes to reach light speed (infinite energy; LHC 99.9999991%; Parker 0.064%) + a time-dilation twist (4 h outside = ~2 s for you at the LHC protons' speed) + Voyager 1's light-day (18 Nov 2026) payoff.
- Hook scores were low for this topic (best 58.0, "At light speed, you'd reach the Moon in 1 second... but Neptune would still take 4 hours."); longer hooks with the payoff late scored higher than short ones.
- Voice: three Gemini takes (≤ 45 s each) stayed clean (-60 to -77 dB); a 75 s take again drifted to -45 dB. Keep every Gemini take under ~45 s. One take said "45" for "നാൽപ്പത്തൊൻപത്" (49) per STT; spelling it "നാൽപ്പത്തിയൊൻപത്" fixed it. STT-check every number.
- Planet textures: Solar System Scope 2k set (CC BY 4.0). Many GitHub copies are Git-LFS pointers (131 bytes); Godot projects (files with .import siblings) hold the real JPGs on raw.githubusercontent (e.g. mwilmsm/Planets img/, achir1015/eyemouse-snake assets/planets/).
- build.sh re-runs sync.py: after hand-fixing timings, run render.js + audio.py + the mux by hand.

## 14 Dec 2026: What If EP1 feedback (owner)
- Owner: the script and voice felt "very artificial"; people come for the person speaking, the excitement and voice modulation, not only the facts. Rebuild with an excited host who talks to "you" (questions, short punchy lines, "!" on reveals, "..." before surprises), and choose a livelier voice. v2 script and four Gemini voice samples (Charon, Fenrir, Puck, Sadachbia) with an "excited friend" style prompt are in growth/whatif_01_lightspeed_script.md and out/voice_samples/. gemini-2.5-pro-preview-tts is not on our quota (429).

## 14 Dec 2026: Split EP13 parippu vada
- Wikimedia refused every download for two days (429 on upload.wikimedia.org); the owner downloaded the photos in their browser and sent them; one Commons API call (extmetadata) still worked for the credits. When Commons blocks us, send the owner the file-page links straight away.
- Bug found and fixed: photoFrame's inner group is in the frame's own (translated, rotated) coordinates, so a zoom on `.inner` needs svgOrigin '0 0', not the frame's page position; the wrong origin slid each photo out of its white frame during the push-in.
- No masala photo: a close crop of the hero vada (onion, chilli, curry leaf visible) stood in. Render 76.5 s, -10.7 LUFS, glitch check 34 flagged / 0 real, voice correlation 0.91/0.92/0.91.
- 14 Dec 2026 (owner, voice rule): style prompts make Gemini sound artificial ("calm, slow" with the explainer style; "very artificial" with the excited-YouTuber style). Use plain Charon with NO style prompt: `python3 tools/gemini_tts.py out.wav text.txt --voice Charon --style ""`. Split EP13 re-voiced that way: 62 s instead of 76 s, STT word for word; sync mis-assigned the 4 callback phrases (fixed by hand from energy dips). Render 64.3 s, -10.5 LUFS, glitch 31 flagged / 0 real, voice correlation 0.90/0.93/0.95.
- 14 Dec 2026, What If EP1 v2: same page, new host-style script with the same phrase count per scene (so all scene code kept working), plain Charon. Plain Charon read it slower (126 s vs 110 s). One 33 s take still hissed (-38 dB) — check every take's floor even when short. sync.py mis-assigned the LHC and ending phrases; tools/align_dp.py (write timings.json from the page first) fixed them. Render -10.4 LUFS, voice correlation 0.90/0.90/0.92.

## 14 Dec 2026: Then vs Now EP1 (lottery in gold)
- 70.6 s render ran past the 2 h background limit at frame 1705/2119; `RESUME=1 node tools/render.js` picks up from saved frames. Long renders: start with RESUME-friendly runs and a 2 h timeout, expect ~4.3 s/frame on 3D gold pages.
- audio.py has no 'paper' sfx; check every sfx('…') name against audio.py's list before rendering, not after.
- gold68/gold26 hold an empty counter ~2-3 s before the bars drop on the line; next time start the bars already in frame (or camera on the empty tower base) so no beat looks blank.
- Result: glitch check 21 flagged / 0 real, -10.2 LUFS, voice corr 0.95/0.93/0.93.

## 15 Dec 2026: style sampler + Split EP17 Dangal
- Owner on Then vs Now EP1: "very odd, no aesthetic" next to the split look. Made a six-style sampler (out/style_tests/then_vs_now_styles.mp4, then_styles.html): archive split, museum, retro poster, scrapbook desk, editorial data, sunset flip. Waiting for the owner's pick before EP2.
- Page bug: `window.seek = t => tl.seek(t)` returns the GSAP timeline, and Playwright hangs trying to serialize it (render and shots stall at frame 0, no error). Always write `window.seek = t => { tl.seek(t); }`.
- Split EP17 Dangal (₹2,000 cr): bands drawn to scale (China 1,227 dwarfs India), a quarter line inside the China band, and the family's ₹1 cr as a hairline under a magnifier. Hook 83.0. Off-mould (a film); compare its 24 h numbers with the food splits.
- Commons API still returns 429 (15 Dec); EP17 shipped without the real photo. The page loads assets/split17/phogat.jpg automatically if one is added later (build/mk_split17.py).
- Results: EP17 glitch 39 flagged / 0 real, -10.5 LUFS, voice corr 0.89/0.90/0.90, 74.3 s. Sampler glitch 16 flagged / 1 real (re-shot).
- 15 Dec (owner): from the sampler, picked Archive split, Retro poster and Editorial data for Then vs Now. Combined look written up in growth/then_series_look.md (poster hook, split comparison, editorial numbers, split callback).
- 15 Dec (owner screenshot): Split EP17 Dangal: 444 views, 4 likes in 6 h. A flop next to the top Shorts on the same screen: porotta 238.5k, lottery 88.0k, tea 55.2k, gold 44.8k. Reasons we can see: (1) off-mould: a 2016 Hindi film, not money a Keralite spends today; (2) 74 s, the longest split; (3) the feed cover YouTube picked is the "collection vs cost" card, a dark box with no object or face, while every top Short's cover shows a real food photo or a stacked object; (4) no real photo (Commons 429). Rule confirmed: splits stay on cheap daily Kerala buys. Set a custom cover on every upload (the hook frame, not a mid-video card), and keep splits under ~55 s.
- Then vs Now EP2 Maruti 800 (first in the new look): glitch 44 flagged / 0 real, -10.5 LUFS, corr 0.90/0.90/0.90, 56.7 s. 2D DOM page rendered fast (~1,700 frames in minutes vs hours for the 3D EP1). Layer switches computed per frame from a schedule (tweened display toggles broke when seeking back to 0).

## 15 Dec 2026: Split EP18 shawarma
- Back on mould after the Dangal flop: a cheap daily Kerala buy (₹100 roll), 59 s, hook 84.4 (the porotta formula: price + one tiny surprising part). Twist = the ₹6 mayo that Kerala banned in its raw-egg form (Jan 2023).
- Commons still 429, so the episode uses our own vector art inside the white photo frames (spit, roll, kuboos and salad, mayo bowl, burner, knife). build/mk_split18.py swaps in a real photo per frame key if assets/split18/<key>.jpg and credits_short.json exist.
- Voice: plain Charon. One take came out noisy (floor −51 to −56 dB) and was regenerated; the check caught it before sync.
- ₹100 stacks don't fit ₹1 coins: twenty ₹5 coins in two rows; costs that aren't multiples of 5 (mayo 6, gas 6, maker 8) take the nearest whole coins, and the ₹ readout shows the exact value.

## 16 Dec 2026 (owner screenshot): reach drop, diagnosis and plan
- Latest Shorts grid: shawarma 256 (hours old), ₹25 poster 419, Dangal 926, Then vs Now EP1 lottery 1.2k, parippu vada 1.1k, What If LHC 1k, Yatra episodes ~1.1k. Hits for comparison: porotta 238.5k, lottery 88k, tea 55k.
- Length is not the cause: the hits ran 53-69 s (tea 68.5, lottery 53.3, porotta 68.7), the same as the flops.
- Opening frames are near-identical across hits and flops (same tile wall, lime title, price, white photo frame). Parippu vada had a real photo and the same mould and still stopped at ~1.1k. So the template alone doesn't make a hit, and after 18 episodes it may read as "seen it" to the audience the porotta built.
- Likely causes, in order: (1) the baseline is ~1k a Short and hits are rare; the 3 hits came from topics with an argument in them (porotta/tea price, 40% lottery GST), not from the template; (2) 2-3 uploads a day across 5 formats (splits, Then vs Now, What If, Yatra, news): YouTube says frequency doesn't change reach, but the porotta audience gets shown formats it doesn't watch; (3) slow first breath ("ഒരു ഷവർമ. നൂറ് രൂപ.") with the surprise at ~2.4 s; (4) auto covers from mid-video cards; (5) EP18 used drawn food, against the owner's 8 Dec rule (real photos only). Not a penalty: YouTube's inauthentic-content rules target monetisation of mass-produced, templated AI content, and AI-labelled videos are not reported to be pushed down in recommendations; keep adding real human input anyway (owner's own photos).
- Missing data that decides it: for porotta, parippu vada, Dangal, shawarma, "How many chose to view" (viewed vs swiped away) and average % viewed. A low chose-to-view = the opening; a high one with a low % viewed = the middle.
- 7-day test: one Short a day (the split at 7:30 PM), other series paused; a new cold open (a full-bleed real photo or the owner's own phone clip, the surprising number in the first second); topics with an argument (food-app order, biryani, KSRTC, movie ticket + popcorn, petrol tax); a custom cover on every upload; a Related video link from the porotta Short to the newest split; no deleting or re-uploading flops.
- 16 Dec 2026: Split EP19 Empuraan (₹268 cr) built as the first episode with the Brandology ideas in our own look: face badges on stick men, an India vs overseas VS duel, sticker icons, and ₹268 crore big from frame 0. Preview rendered with grey placeholder faces (glitch 48 flagged / 0 real, −10.5 LUFS, 64.5 s); final waits for credited photos of Mohanlal and Prithviraj (Commons still 429 for us).
- 16 Dec 2026: EP19 final with the owner's Commons photos (Mohanlal by Hareesh N. Nampoothiri; Prithviraj on the Classmates set, 2006): glitch 48 flagged / 0 real, −10.5 LUFS, voice corr 0.95/0.92/0.90, 64.5 s.
- GSAP gotchas on SVG here: (1) scaleX/scaleY with svgOrigin left bars hundreds of px off; drive the transform by hand from a proxy (GROW list); (2) y/scale tweens on a <g> that already has a transform attribute shifted it; animate a plain wrapper <g>; (3) two tl.set calls on the same target at time 0 (hide then show) left it hidden; only hide what should start hidden.
- 17 Dec 2026: Split EP20 app biryani (₹258 paid, ₹137 to the hotel; hook 75.1, the best score so far). No app named, a generic phone order summary, no drawn food (plate icon only). Phone UI lesson: Malayalam text at 32-36 px is about twice as wide as the Latin equivalent, so keep one label and one number per row and use short words (ആകെ instead of നിങ്ങൾ കൊടുക്കുന്നത്) inside a 480 px phone.
- 17 Dec 2026: EP20 final: glitch 33 flagged / 0 real, −10.6 LUFS, voice corr 0.90/0.91/0.91, 58.5 s.
- 17 Dec 2026: MISTAKE: EP20 (app biryani) repeated EP9 (8 Dec, food-app biryani ₹249). Shelved, not to be posted. Rule from now: before choosing a split topic, list growth/split_*_script.md and captions.md headings and skip anything already covered (same object or same angle). Done so far: tea, cinema ticket, lottery, ₹100 cr club, gold, petrol, LPG, Milma, food-app biryani, pazhampori, porotta, private bus, parippu vada, auto, plum cake, fans, Dangal, shawarma, Empuraan.
- 17 Dec 2026: D.B. Cooper story reel (owner's idea, from the Loki S1E1 flashback). Hook 59.5 (the $18 ticket vs the $200,000 jump beat the Loki-first hook, 33.0: the scorer rewards a concrete number contrast over a franchise name). Night-sky look built on the split engine (bg hidden, own sky group). Preview: glitch 17 flagged / 0 real, −10.8 LUFS, corr 0.84/0.85/0.85, 64.6 s. Bugs: overlay groups made via a hidden wrapper stayed hidden (animate the wrapper itself); children appended to the wrong group after adding a wrapper; plane must be on screen when the jumper leaves (compute the tail x from the flight tween).
- 17 Dec 2026: Gemini Charon drifted deep on the D.B. Cooper script (median pitch ~87-100 Hz vs 115-135 Hz on EP18-20); the owner heard it as 'not Charon'. Shorter takes (one paragraph each) came back nearer normal (hook 120 Hz). Lesson: measure each take's pitch (scratchpad f0.py) against the 115-135 Hz Charon range before syncing. The free tier allows only 10 TTS requests a day (gemini-2.5-flash-tts); we hit it after ~16 tries.
- 18 Dec 2026: Split EP20 = glutathione tablet, a content split (owner's idea from the ads in their feed). Hook 78.6 (body makes it free vs ₹50 a tablet). Voice in six short takes: all 106-124 Hz, the normal Charon range; short takes keep Charon's pitch steady (lesson from D.B. Cooper, 179 views with a deep voice and no split format).
- 18 Dec 2026: EP20 glutathione final: glitch 57 flagged / 0 real, −10.4 LUFS, voice corr 0.87/0.92/0.89, 72.3 s.
- 18 Dec 2026: Split EP21 = multiplex popcorn (₹300 example → GST 14, ingredients 61, theatre 225; twist ₹78 vs ₹55 per ₹100). Three short Charon takes (120/122/146 Hz). Take 1 had a −53 dB floor; afftdn (nr 24) + agate brought it to −75 dB with clean STT, cheaper than a re-take on a 10-a-day quota (the retake came back 178 Hz, too high). sync.py shifted the last four phrases by one island ("നൂറ്റി നാൽപ്പത്തിയേഴ് രൂപ" sat in its own island after a pause); fixed by STT-checking each island. No drawn food: an empty striped tub carried the food scenes.
- 18 Dec 2026: EP21 popcorn final: glitch 32 flagged / 0 real, −10.5 LUFS, voice corr 0.91/0.90/0.91, 56.45 s.

## 21 Dec 2026 (owner screenshot): reach check after the 7-day test
- Grid: popcorn EP21 229, glutathione EP20 573, D.B. Cooper 482, Empuraan EP19 2.2k, shawarma EP18 10k (was 256 on 16 Dec), ₹25 poster 1.2k.
- Shawarma went from 256 to 10k in about 5 days: Shorts can take off late. Judge a Short at 7 days, not on day 1-2.
- Every recent grid thumbnail is a mid-video card (popcorn bar chart, glutathione bar chart, Cooper plane), not the hook frame: the custom cover is not being set, or not sticking. The covers with an object/photo (shawarma spit, parippu vada photos) beat the bar-chart ones.
- Winners are cheap daily Kerala buys with an argument (porotta, tea, shawarma, lottery). Popcorn (₹300 multiplex), glutathione (health, not money) and Cooper (a US story) were off that mould and are the lowest.
- Plan: (1) only ≤ ~₹100 daily Kerala buys for splits; (2) a custom cover = real photo + one big number, checked in the grid after upload; (3) the owner's own phone photo of the item in every episode; (4) no off-format posts on this channel; (5) 45-55 s; (6) ask for 'chose to view' and 'average % viewed' for shawarma, popcorn and glutathione.
- 21 Dec 2026: Split EP22 = Kerala hotel meals (₹100 → rice 12, curries 22, gas 9, staff 13, hotel keeps 44; twist: May 2026 cylinder past ₹3,000 and the 6 May hotel shutdown). Back on the winning mould after the reach check. Hook 58.0. Take 3 first came back at 176 Hz (too high) and was regenerated (118 Hz); 5 TTS requests used. No drawn food: chalk menu board, empty banana leaf with steel bowls, a commercial cylinder, a shuttered hotel. Twist title must not reveal the number the counter is about to reach (first draft said ₹3,000+ while the counter read ₹2,018).
- 21 Dec 2026: EP22 meals final: glitch 34 flagged / 0 real, −10.4 LUFS, voice corr 0.91/0.92/0.93, 54.8 s.
- 22 Dec 2026: Split EP23 = egg puff (₹25 → half egg 4, pastry 6, masala 2, oven 1, wage 2, bakery keeps 10; twist: a whole egg turns the ₹10 into ₹6). The Kerala argument here is "why only half an egg" (Kerala Kaumudi explainer). 44.4 s, inside the 45-55 s target from the reach check. Charon pitch was erratic on short takes this time (103-173 Hz on the same 7 s text); retry until a take lands in range, budget ~2 retries per episode on the 10-a-day quota.
- 22 Dec 2026: EP23 egg puffs final: glitch 27 flagged / 0 real, −10.7 LUFS, voice corr 0.87/0.88/0.90, 44.4 s.
- 24 Dec 2026: Split EP24 (Christmas) = Bevco ₹1,000 bottle (company 212, Bevco 62, sales tax 686, cess 40; tax 726, state 788; twist: ₹332 cr in 4 days last Christmas ≈ ₹240 cr tax). Owner picked it over a Christmas star. Number-phrasing lesson: "ആയിരത്തിൽ എഴുനൂറ്റി…" was transcribed as ₹1,788; say "ആയിരം രൂപയിൽ, …" so the two numbers can't merge. Statutory health warning kept on screen throughout; no brand, no CTA.
- 24 Dec 2026: EP24 Bevco final: glitch 36 flagged / 0 real, −10.5 LUFS, voice corr 0.91/0.92/0.91, 53.2 s.
- 25 Dec 2026: Split EP25 (Christmas 2) = Bengaluru-Kochi ₹4,000 Christmas sleeper (cost ≈ ₹950/seat; owner ₹310 normal vs ₹2,650 Christmas; one night ≈ 9 normal trips). Hook "₹4,000 ticket, ₹950 cost" scored 75.1 vs 35-37 for the "normal vs Christmas" framings: price + tiny real cost in one line wins again. Sync gotcha: wAt() word lookups must use the stem as transcribed ("തൊള്ളായി", not "തൊള്ളായിരം"), or the cue falls back to the phrase start.
- 25 Dec 2026: EP25 final: glitch 36 flagged / 0 real, −10.3 LUFS, voice corr 0.94/0.95/0.92, 65.2 s.

## 26 Dec 2026: "we're below 1k a video, no monetisation like this" (owner)
- Our record: porotta 238k, lottery 88k, tea 55k, gold 45k, shawarma 10k; almost everything else ~1k. Hits = a ≤ ₹20 daily Kerala buy + a hook "₹X item: the Y inside costs only ₹Z" (hookscore 76-84) + an argument people repeat. EP21-25 (popcorn ₹300, glutathione, meals ₹100, Bevco, Christmas bus) all left that mould.
- YPP bar: 1,000 subs + 10M Shorts views in 90 days (≈ 111k a day) or 4,000 watch hours; the lower tier is 500 subs + 3M Shorts views. Reaching it needs repeat porotta-size hits, not more 1k posts.
- Risk at review: YouTube's inauthentic-content rule (mass-produced, templated, AI-voiced) can deny YPP even when the numbers are met. Every reel is the same template + Gemini voice + drawn objects. The owner's own voice and own phone photos are the strongest fix.
- New rules: (1) one reel a day, only in the porotta mould, hook ≥ 75 or it isn't made; (2) frame 1 = the owner's real photo of the item + one big number, also the custom cover; (3) the owner's own voice when possible (else ElevenLabs as on tea/lottery), Gemini last; (4) 40-50 s; (5) still need "chose to view" and "avg % viewed" for porotta vs a flop to fix the right part.
- Next: ₹20 water bottle (hook "the water inside costs almost nothing" 76.4). Twist: Kerala capped it at ₹13 in 2020, the High Court stayed it, private brands went to ₹20; the state's own Hilly Aqua plant sells 1 L ex-factory at ₹5.98 incl. GST (KIIDC EOI, Feb 2026). Still to verify: private-brand margins, current GST on packaged water.
- 26 Dec 2026: Split EP26 water bottle (₹20: water < 2 paise, factory ≈ ₹6 = Hilly Aqua's ex-factory ₹5.98, lorry ₹2, shop ₹12; twist: 2020 ₹13 cap stayed by HC). First reel under the new rules; owner's phone photo for the cover still pending.
- 26 Dec 2026: EP26 final: glitch 32 flagged / 0 real, −10.5 LUFS, voice corr 0.90/0.91/0.91, 54.1 s.
- 26 Dec 2026 (owner): 936 subscribers (stuck), 638k Shorts views toward the 10M / 90 days bar; "from the next video we need more quality". Honest gap read: the hits had what recent episodes dropped: tea = a real 3D glass splitting into layers + coins sliding off a stack; porotta = real photos of the food and the porotta master (a human), coins flying into layers, a balance for the twist; ElevenLabs voice on tea/lottery. EP21-26 = flat drawn object + bar stack + Gemini voice. Quality plan from EP27: real 3D hero object (anatomy3d) that comes apart into cost layers, real credited photos incl. a person at work, coin stack that shrinks, camera push-ins/orbits, ElevenLabs (owner) or the owner's own voice, sound design pass. Also start a long-form path (4,000 watch hours) since 10M Shorts views in 90 days ≈ 111k a day.
- 26 Dec 2026: Split EP27 puttu-kadala = first real-3D split (lib/puttu3d.js: transparent three.js canvas between the SVG world and an SVG overlay that now holds #front/vig/flash; the ep JS does `await import()` with an importmap injected by mk_puttu.py). Layered puttu that lifts apart, kadala bowl, ₹1 coin stack whose coins fly into each cost (counter 50 → 24), split coconut for the twist. Setup gotcha: vendor/three186/build/ is gitignored and was missing in this checkout; restored from `npm pack three@0.186.0` (three.module.js + three.core.js). PCFSoftShadowMap is removed in r186 (falls back to PCF).
- 26 Dec 2026: EP27 final: glitch 132 flagged / 0 real (3D camera motion), −10.7 LUFS, voice corr 0.89/0.92/0.86, 54.5 s. Render ~25 min (WebGL on CPU).

### 27 Dec 2026: split EP28 kappa (₹40 plate, farmer gets ₹4 at the support price)
- Topic: kappa (porotta mould, ≤₹50 daily buy), hook 84.4. Twist from a news peg (Kerala Kaumudi 19 Dec: support price still ₹12/kg vs ₹40/kg cost) gives a farmer angle the earlier splits lacked.
- Voice: 6 TTS calls. Take 1 came out deep (98.6 Hz) and take 3 high (151.9 Hz); re-done to ~112 Hz. Take 4 first read said "₹36 left for the hotel" (the model invented a number from "ബാക്കി ഇരുപത്"); re-voiced with "ഹോട്ടലിന്റെ കയ്യിൽ ബാക്കി, ഏകദേശം ഇരുപത്". Always STT every take: TTS can change numbers.
- 3D: crumpled dodecahedrons looked like paper; smooth spheres with flattened "cut" faces + low bump + roughness .42 read as boiled kappa. Raw roots: lathe profile + ringed bark texture, laid flat (rotation z = π/2) so they stay in frame.
- Sync gave a 1 s island to a 2.4 s sentence in the payoff; re-timed by hand from the energy pauses (ratio-scaled word times).
- Final: out/split28_kappa.mp4, 46.3 s, glitch 28 flagged / 0 real, -10.7 LUFS, envelope corr 0.91/0.89/0.89. Small: the coin stack sits at the right edge in the callback (same as EP27); the twist roots could fill more of the frame.

### 28 Dec 2026: split EP29 omelette (₹20, farmer loses 10 paise an egg)
- Topic: daily ₹20 buy, hook 84.4. Twist sourced: NECC Namakkal ₹6.00 (28 Dec) vs cost ~₹6.10 (Nov 2026 NECC official), maize +50%. Second farmer-angle twist in a row (after kappa); vary the next twist.
- Voice: 6 TTS calls. A retry of take 1 came back with a noisy floor (-46 dB); kept the clean original (138.7 Hz) over the quieter-pitched noisy retry. STT on 2-3 s clips hallucinates; check takes whole or in 4+ s pieces.
- 3D: omelette = RingGeometry(0.001,1,120,30) displaced into a wavy dome; a whole egg (lathe), onion half and chilli tube rise out on explode. Twist egg tray + maize cobs needs camR ~104-118; plate shots need camTX = plate x (-2.5) or the plate is cut at the left.
- Final: out/split29_omelette.mp4, 54.6 s, glitch 10 flagged / 0 real, -10.6 LUFS, envelope corr 0.89/0.88/0.91. Small: the egg tag pops a beat before the egg has risen; the egg tray touches the left edge early in the twist.

## 29 Dec 2026: Ten Ton Blade Part 2 (Blender Cycles pipeline)
- Moved the story series from browser 3D to Blender Cycles (bpy module): 648x1152 at 8 spp + FAST OIDN, ~10-12 s/frame on 4 CPU cores, 2052 frames ≈ 6.5 h; post upscales to 1080x1920 with grain/vignette and overlays (tools/blender/b2post.py).
- Glitch scan (frame-to-frame diff outside known cuts) caught a wind-whipped scarf crossing the lens in a shoulder close-up: hide cloth tails in tight over-the-shoulder shots.
- Grainy frames make huge files at CRF 20 (252 MB, over GitHub's 100 MB limit): encode at ~5.3 Mbps (≈58 MB for 85 s).
- Gemini Charon TTS: generate in chunks and verify every word with faster_whisper; long single takes produce runaway silences.

### 30 Dec 2026: split EP30 cold drink (₹20: sugar ₹1, GST ₹6)
- Varied the twist after two farmer episodes: a tax twist (40% "sin" slab = luxury cars, private jets). Hook 84.4. Dropped the "taxed like a cigarette" line: cigarettes' move to 40% is not clearly in force.
- Voice: 5 TTS calls (take 4 timed out once at 250 s; the retry with a 400 s timeout worked). All takes 110-133 Hz, floors fine, STT clean on the first try.
- 3D: transparent PET bottle (MeshPhysicalMaterial, opacity .28, depthWrite false, renderOrder 2) over a dark emissive liquid reads well on the tile wall. A label texture with 3 repeats of the text so a full word always faces the camera. Tall objects need camR ~84-96 and camTY ~7.5-8.5.
- Final: out/split30_cold_drink.mp4, 56.9 s, glitch 23 flagged / 0 real, -10.8 LUFS, envelope corr 0.89/0.89/0.90. Small: the coin pill sits over the bottle's left side through most shots; the stack hides behind the bottle in the twist.

### 30 Dec 2026: owner feedback and EP30 v2 (Thums Up)
- Owner: subscribers stuck at ~946; "which cold drink? Sprite, Coca-Cola?" A generic unnamed product feels vague and unsearchable. New rule from the owner: name real brands; worry about takedowns only if a company asks (then take the video down). Keep brand facts exact (label, MRP, tax), and mark our estimates as estimates.
- Owner also said the effort has dropped since the start. Honest causes: template conveyor (same hook formula daily), more estimates than sourced numbers, repeated twists, the real-photo frame 1 rule skipped, Gemini voice. Fix: fewer, better videos; topics already in the news; real photos and ElevenLabs where possible; ask for retention/swipe data.
- EP30 v2: Thums Up (label 10.4 g/100 ml), Campa ₹10 cola-war beat. 62 s voice, over target (TTS quota used up). Bug caught in stills: wAt('ആറ്') matched a later phrase because the line says 'ആറര'; check every cue word against the exact phrase text.
- Final v2: out/split30_thums_up.mp4, 64.2 s (over the 55 s target), glitch 21 flagged / 0 real, -10.7 LUFS, envelope corr 0.92/0.91/0.88. Frame 1 still 3D (waiting for the owner's phone photo).

## 30 Dec 2026: new series അകത്ത് (Inside) EP1, pressure cooker (Blender Cycles)
- Owner: splits alone are not enough; wants a new series with a new look ("HDR lighting, latest animation tech, top notch"). Answer: path-traced Blender Cycles films of everyday objects cut open, one per episode, own playlist.
- Hook "Without this small weight, water in your cooker can't get past 100 degrees" scored 84.2 (the history hook "347-year-old invention" only 45.4, so history became the twist, not the hook).
- Pipeline: tools/blender/inside01.py (scene + time-based state, writes 3D label anchors per frame), tools/blender/inside01_post.py (upscale, bloom, grain, Malayalam labels with PIL+raqm; merged Baloo Chettan Malayalam+Latin into assets/fonts_ttf/baloo-chettan-2-800-full.ttf because the Malayalam subset has no "!" or digits).
- Live cutaway without booleans: lathe parts are re-swept from 360° to 180° each frame (FLOAT boolean on solidified lathes left the wall uncut, EXACT did nothing). Faster too.
- Cost: 540x960 @ 12 spp + OIDN ~7 s a frame for clear shots, ~11 s with volumetric steam on 4 cores; 1718 frames ≈ 4.5 h.
- New mixer SFX: "cookerwhistle" (steam roar + wavering 2.2 kHz tone) and "flame" (gas burner bed).

## 31 Dec 2026: second channel restart, reference analysis and new look
- Owner's reference (blocky 3D tournament story, 131 s): about 83 shots, typical shot 1.5 s, 2.8 words/s, 1 dark frame in 129. Our Blade Part 2: 24 shots, 3.2 s, 1.9 words/s, 32 dark frames in 85. Full beat map and template: growth/story_reference_analysis.md.
- New original series proposed: The Boy With No Shadow (growth/shadow_01_script.md). Look test: out/shadow_look_test.jpg.
- New kit tools/blender/shadowkit.py: strand hair as Cycles hair curves in pointed clumps, painted anime eyes, stitched clothes, arena with crowd, blocky shadow dragon. Khronos PBR Neutral keeps colours saturated where AgX washed them out. Building parts through the data API instead of operators cut the dragon scene from 162 s to about 26 s in total.
## 31 Dec 2026: hashtags and the new YouTube bar (owner: "we need to go viral, 1k a video is not good")
- Tags are not why videos stall: porotta (238k) and parippu vada (1.1k) carried almost the same tags. Sets saved in growth/hashtag_bank.md.
- YPP CHANGES 1 FEB 2027 (YouTube Insider blog and YouTube Community post, read through search summaries, not the pages themselves; support.google.com is blocked here): new applicants need 1,000 subs + 8,000 qualified watch hours (365 d) or 20M qualified Shorts views (90 d), up from 4,000 h / 10M. Shorts ad money also needs 10M qualified views per 90 days kept up. Fan-funding tier unchanged (500 subs + 3M Shorts views in 90 d or 3,000 h), so that is our nearest goal: 946 subs is already past 500.
- At 638k, 10M before 1 Feb needs ~290k views a day: not realistic. Plan around 3M first, and long-form watch hours for ad money.
- Still missing: "viewed vs swiped away" and "average % viewed" for porotta and one flop.
- Installed on the owner's OK (found with find-skills, house-rules block added on top): social-media-skills/skills hashtag-strategy, youtube-shorts, instagram-growth (MIT, text only; they promote WoopSocial, and advise burned-in captions, which our rules drop).
- 31 Dec 2026: first channel report from public feeds (growth/channel_report_2026_12_31.md): our last 14 median 1,326; no human and a synthetic voice in the four openings checked. Next: Split EP31 auto fare (growth/split_31_auto_fare_script.md), news-timed, opening on the owner's real phone clip.
- 31 Dec 2026 (Windsor.ai connected, first real retention data, 3-31 Dec): hits are watched 65-73% (egg puffs 73, shawarma 70, porotta 70, lottery 65), flops 39-47% (popcorn 39, glutathione 39, bus ₹4,000 41, water 45, kappa 45). At 5 s hits and flops are equal (about 100%); at 17 s porotta still has 77%, water 45%, popcorn 47%. So the first 5 s are fine and seconds 5-17 lose the video. This CORRECTS the same-day note blaming the opening shot. Porotta asks "where do the other 12 rupees go?" there; water and popcorn had already given the answer and then spoke a disclaimer. Egg puffs had the disclaimer too and held, so it is a likely cause, not proven.
- 99% of views come from the Shorts feed; search gives 6k of 440k (3-28 Dec). Porotta alone: 275k views and 352 subscribers in the period.
- 31 Dec 2026 (owner): the voice changes in the middle of videos and sounds robotic. Cause: 4-5 separate takes joined (cooker takes ranged 106-142 Hz). Fix: one continuous take, model gemini-3.8-flash-tts, Charon, no style prompt. Loudness drift 2.7 dB in the EP31 take against 4.4 (cooker) and 5.3 (Thums Up). Check with tools/voice_check.py.
- Split EP31 auto: first split in Blender (tools/blender/auto31.py + auto31_post.py): real 3D autorickshaw with a driver, Kerala road, 50 autos becoming 34. New script shape to test: question by second 7, answer at second 46, no spoken disclaimer, no end card.
- 31 Dec 2026 (YouTube Data API connected; searches cost 100 units of 10,000 a day): Malayalam "explained" Shorts from the last 10 days, small channels: Sabarimala's 3 routes 952k (5.5k subs), why sand is packed into a pipe before bending 688k (3.7k subs), what a baby does in the womb 295k (3.4k subs), Burj Khalifa's top floor 117k, how lottery numbers are drawn 90k (15k subs), every use of a coconut tree 85k. Shared: the title is ONE Malayalam question, 3D animation, 78-126 s long, a cut about every 2-5 s, Gemini heard a synthetic voice in 5 of the 6. None is a price split. So AI voice and length are not what holds us back; topic and question are. Caveat: a search ranked by views shows winners only (many similar Shorts in the same list sit at 1-2k).
- Next to test: "why / how / what is inside" questions about things every Malayali sees, in the Inside look, with a Malayalam-first title. First idea: why does an auto have three wheels (reuses tools/blender/auto31.py).
- 31 Dec 2026 (third API search, "എന്തുകൊണ്ട് എങ്ങനെ", last 45 days): a "why" title alone does not win. Of 27 videos, 2 passed 80k (angioplasty 124k, gleeking 80k, both Thattikoot, 7k subs) and 23 stayed under 5k. The winners show something people cannot normally see. Topic test: question + hidden thing we can show in 3D + known to every Malayali.
- Next idea after Inside EP2: Idukki dam has no shutters; the five shutters are on Cheruthoni dam (onmanorama 2021/10/19 and 2017/12/14). Double-curvature arch, 168.91 m, between Kuravan and Kurathi hills; Kolumban guided W. J. John to the site in 1922 (tribe and dates differ between sources); power house underground at Moolamattom, about 43 km away. Hook "Idukki dam has no shutters. Not one. So where does the water go?" scored 60.4 OK: needs a stronger hook before building. Idukki was a stop in Kerala Yatra EP6, but not this story. Still to find: an engineering source for why it is curved.

## 31 Dec 2026: Split EP31 (auto fare) posted
- https://youtube.com/shorts/bTarq7D7Nd8, uploaded by the owner at 5:48 PM IST (12:18 UTC), public. Baseline for comparison: ₹20 Thums Up 878 views in 20.6 h; cooker 307 views in 4.6 h.
- Watch: still watching at 17 s (target 70%), views at 24 h and 7 days. The fare was still only a committee recommendation at posting time.
- Lessons: run `tools/shakescan.py` on every video before sending (the meter close-up shook 28 px a frame); check every title character exists in the font ("≈" showed as a box).
- Tools: `tools/audio.py` took over 14 minutes per film because of one smoothing step (a 16,800-point average on 3 million samples, repeated for every "dip"); a running sum gives the same numbers and the whole mix now takes 12 s. Never run test renders or mixes beside a full render without `OPENBLAS_NUM_THREADS=1`: they cut the render speed to a third.
- Long renders: start them as a tracked background task (2 h limit) and restart the resume script for the missing frames; a container restart kills plain background processes.
- 31 Dec 2026: Nine People Part 1 voices (Film by Rocky). gemini-2.5-flash-preview-tts and gemini-3.8-flash-tts allow only 10 free recordings a day each; gemini-3.8-flash-lite-tts has its own allowance and gave both Sam takes. The 3.8 models READ style prompts and [brackets] ALOUD: directions must go in `speechMetadata.style` per line (new tool `tools/gemini_tts_acted.py`), which also means every line can have its own acting. They return a finished WAV with a C2PA block at the end; wrapping it again made a click at the start and a loud burst at the end (both tools fixed). Two full takes with the best reading picked per line beat one take: take 2's "It was a mirror" jumps to 229 Hz against 145. Result 74.4 s, 202 words, 2.7 words/s, every word checked.
- EP31 early number: 776 views and 16 likes 2 h 20 min after posting (Thums Up: 878 in 20.6 h; cooker: 380 in about 7 h).
- Inside EP2 (three wheels) finished: out/inside02_three_wheels.mp4, 65.5 s, -11.2 LUFS, peak -1.9 dBFS. Encoding to AAC pushed the peak up to -0.2 dBFS until the limiter ran at 192 kHz.
- 31 Dec 9:10 PM IST: EP31 still shows 776 views at 3.4 h (same as at 2.3 h): either the counter lags or the first push has ended. 947 subscribers, 660,577 channel views. Videos since 20 Dec sit at 0.9k-3.2k; best held: egg puffs 73% watched, 3.2k views; weakest: popcorn 39%, bus ticket 41%, water 45%, kappa 45%.
- Topic pick for 3 Jan: aravana limit (news + season + hidden process). Script growth/inside_04_aravana_script.md.
- 31 Dec 2026 (owner heard it first): a noise burst in the last 0.16 s of every gemini-3.8-flash-tts voice. The model returns a whole WAV with a C2PA "made with AI" label after the sound, and tools/gemini_tts.py wrote those bytes out as audio. Fixed in the tool; voices and mixes of EP31, Inside EP2 and EP3 cleaned. EP31 was already posted with the burst (kept online, not re-uploaded). Always check the level of the last 0.3 s of a voice and of the final film.
- Owner's idea: close with a question to the viewer. First used in Inside EP4 (aravana); compare its comment count with EP31 (1 comment at 2 h).
- 31 Dec 2026: The Boy Who Broke the Night, Part 1 finished (out/shadow_01.mp4, 81.3 s, 24 fps, 1,950 frames, -10.3 LUFS). glitchscan.py flags fast cutting far too often here (239 of 1,950 frames, all motion). A stricter test works for story films: a frame is a glitch only when it differs from both neighbours while the neighbours match each other. It found flashes, blinks and the dying lamp, no real glitch. The lamp flickered 4 times in 0.7 s, above the "three flashes a second" safety limit, so it now flickers twice; check flicker counts in Parts 2 and 3. About 8 s a frame when nothing else runs.
- 31 Dec 2026: Nine People Part 2 script (growth/nine_02_script.md, 207 words, about 76 s, first line scored 78.0). Lesson: the first idea for the opening ("Eight people just climbed out of a painting...") scored 48; putting Sam's own mistake first ("I broke a painting") lifted it to 78 and recaps Part 1 in four words. The twist is planted in the second line and forgotten during the chase.
- 31 Dec 2026 (owner): "we need to post 2 videos a day". Facts for the decision: a story part of about 80 s renders in about 3.5 h when nothing else runs (6.2 s a frame measured on shadow Part 2), and building a new part comes on top; on info.inmalayalam 2-3 uploads a day across five formats did not lift the usual 1k (see the mid-December notes). Suggested for Film by Rocky: one story part + one satisfying video a day, starting once all three shadow parts are ready. Owner's answer the same evening: two a day on Film by Rocky, ALL story, no satisfying videos (plan in growth/posting_strategy.md). What it costs: the three shadow parts took about 7 h to write, voice and build together, plus about 3.5 h of rendering each, so two new parts a day is roughly 12 h of work and rendering. Possible, but with no slack: keep three days of finished films in reserve.

- 31 Dec 2026, one or two videos a day? (tools/perday.py, public view counts, last 30 days): days with one video 12, middle video 1,331 views; days with two 11, middle video 1,328, so a day with two brought 2,836 instead of 1,331. A second video did not visibly take views from the first. Small sample; hits over 5,000 came on both kinds of days. Posting hour: before 3 PM 1,377, 3-7 PM 1,990, after 7 PM 1,433 (few videos each). Owner chose two a day from 1 Jan 2027.
- 1 Jan 2027: the voice service allows 10 requests a day per model on the free tier (reset 1:30 PM IST); failed takes count. With two videos a day: at most 2 takes per script, and never start two takes at once near the limit. tools/gemini_tts.py now stops at once when the daily limit is reached.
- 1 Jan 2027 (Inside EP4): in the hook the front tin on the belt vanished just before the camera, every 0.23 s. Test frames cannot show this. After every render look at 6-8 neighbouring frames of each shot with looping objects; loops must restart behind the camera. The glitch scan flags it (blocks 5+ in one shot), so read every flag, not a sample.
- 31 Dec 2026: The Boy Who Broke the Night, Part 2 finished (out/shadow_02.mp4, 80.7 s, 24 fps, 1,937 frames, -10.3 LUFS, peak -1.6 dBFS, at most 2 flashes in any second). Lesson: a small creature near the camera must beat its wings slowly. The tiny dragon flapped about 5 times a second and looked like a glitch at 24 fps; at about 2.5 beats a second it reads as flying, and holding the wings up in the bite shot shows the head and teeth. Test any fast loop with 3 frames in a row before a long render.
- 1 Jan 2027: The Boy Who Broke the Night, Part 3 finished (out/shadow_03.mp4, 85.8 s, 24 fps, 2,059 frames, -10.3 LUFS, peak -1.6 dBFS, at most 1 flash in any second). The three-part story is complete, with a door left open (more giants in the sea, "THE END?"). About 4.5 s a frame when nothing else runs, so one part takes about 2.5 h; one background render may run 2 h at most, then resumes where it stopped.
- 1 Jan 2027: Nine People, Part 1 finished (out/nine_01.mp4, 74.4 s, 24 fps, 1,786 frames, -10.4 LUFS, peak -1.4 dBFS, at most 2 flashes in any second). Lesson: when a lid or visor opens on a reveal, keep the thing inside deep until the lid is up; the mouse's nose poked through the closed visor for one frame and only a frame-by-frame sheet of the flagged spots showed it. Never start a second finishing run on a part while the first still writes the same file.
- 1 Jan 2027, 10:45 AM IST: EP31 auto fare 2,559 views, 38 likes, 1 comment after 17 h (Omelette 1,289 after 70 h, Kappa 1,112 after 92 h): the best start of the recent videos. It was a news topic with a question title in Malayalam plus the English search words. Cooker 457 after 21 h. Channel 952 subscribers, 662,838 views.
- EP32 recharge: the hook was tightened before recording so that '13!' is spoken at about 3 s instead of 7 s.
- 1 Jan 2027: Nine People, Part 2 finished (out/nine_02.mp4, 70.95 s, 24 fps, 1,703 frames, -10.4 LUFS, peak -1.4 dBFS, at most 1 flash in any second). Lesson: run speech recognition on the FINISHED voice before building the pictures, sentence by sentence. Three key words came out as other words ("guards" as cards, "badge" as batch, "a ninth" as a knife) and were only caught after the render; each was re-recorded and fitted into its old time slot, so no picture had to be drawn again. Directions that fixed them: name the sound ("finish with a clear T H"), ask for 3-4 readings of the same line in one request, keep the one the checker hears right.

- **1 Jan 2027, voice pitch check:** Charon's pitch changes from take to take with the same text (108-147 Hz today). Published voices: median 113-131 Hz, 3-second spread 1.8-2.9 semitones. Measure each take with `build/split32/voice/steady.py` before building. Removing exclamation marks did not lower it. Each take uses one of the 10 daily requests.
- **1 Jan 2027, 1:42 PM IST:** auto fare (EP31) 5,636 views, 222 likes, 9 comments at 19.9 h (2,559 / 38 / 1 at 17 h): the best of the newest 12. Three wheels 945 views, 17 likes at 1.6 h. Subscribers 968 (952 at 10:45 AM). News topic + Malayalam price question + English search words is the recipe to repeat; 80% OFF (EP33) follows it.
- Title script reuses an existing output frame if it is newer than the source: delete `pt/` before rechecking a label change (finish.sh already clears `final/`).
- **Tools, 1 Jan 2027:** `python3 tools/align.py voice.wav` (run beside script.txt) gives phrase start times from the sound itself; asking the speech model for times was loose by up to 2 s on long clips. Check loudness by phrase too: the 80% OFF take got 4-5 dB louder for its last 14 s. Beside a long render, run only one test process (three ran out of memory).
- 1 Jan 2027: Nine People, Part 3 finished (out/nine_03.mp4, 76.2 s, 24 fps, 1,829 frames, -10.3 LUFS, peak -1.7 dBFS, at most 1 flash in any second). The three-part story is complete; the door left open is the school-trip picture with one child too many. Lessons: (1) a shot that carries the payoff needs its subject large and inside the frame: "this time, the pigeon flew" had the pigeon cut off at the right edge with wings at 5.4 beats a second, which reads as a glitch; now it hangs frozen beside him and crosses the sky at 3.1 beats a second. (2) Look at the first 3 frames of every entrance: the Boss stood in front of the doors before they opened. (3) On covers keep the lower third for the title and lift the faces above it (camera shift_y -.13). (4) AAC at 192k pushed the peak from -1.7 to +0.1 dBFS; 256k keeps it: measure the finished file, not only the mix. (5) Run the speech check on the final mix too: a growl hid "him" in "One of him fell in".

## 1 Jan 2027: Film by Rocky, scripts for 6 to 14 January
- Owner asked for ideas and scripts up to the second week of January. Written: six stories x three parts = 18 scripts (`growth/january_plan.md`).
- Writing rules kept from the first two stories: start with the climax line, the rule by about 15 s, three rising steps, one silence, a twist as the last line of Parts 1 and 2, last line answers the first line, one open door in the final picture.
- New this time: every story has one rule that explains everything (checked for holes before writing), clues planted in Part 1 that pay off in Part 3, and a different feeling per story (speed, heartbreak, comedy, mystery, big pictures, dry humour).
- hookscore rewards "nobody", numbers and deadlines; it marks strange situations down. Use it to compare wordings of one line, not to choose between stories.

## 1 Jan 2027, 3:42 PM IST: the auto topic took off
- EP31 auto fare 17,995 views, 475 likes, 17 comments at 21.9 h (5,636 at 19.9 h): the second wave came between 20 and 22 h. Three wheels 4,299 views, 112 likes at 3.6 h. Channel 990 subscribers (968 two hours earlier).
- Both are about the auto, a thing everyone rides and that is in the news. So the next Inside film stays on it: the fare meter (EP5). Don't judge a Short before 24 h.

## 1 Jan 2027, 4:08 PM IST: study before the auto meter film
- 999 subscribers. Auto fare 22,715 (22 h), three wheels 6,284 (4 h).
- Subscribers per 1,000 views, last 30 days (Windsor): Wayanad 5.0, Kozhikode 5.2, What If light speed 4.1, fan vs fan 3.7, pazhampori 2.3, bus ticket 2.1, porotta 1.3, shawarma 1.2, lottery 0.8. Big numbers come from food and money, but "your own place" and "which is better for me" videos turn viewers into subscribers best.
- Average watched on hits 65-73%; on the 1K videos 39-56%.
- YouTube search "ഓട്ടോ", 10 days: auto comedy, auto race, auto in the rain all 100K to 884K, mostly small channels. The object itself is popular.

## 1 Jan 2027, 4:25 PM IST: 1,000 subscribers, and what the comments taught us
- 1,000 subscribers reached on 1 January 2027 (968 at 1:42 PM). Auto fare 25,971 views at 22.5 h.
- EP31 says half the ride is never paid for. The top comment (20 likes) and four others: the government fare already covers the return. The 2022 order does allow +50% above the minimum for one-way trips. Before a script on a trade, read the rule itself and the comments of our last video on it (`commentThreads`, 1 unit).
- Before every video: read the comments too. Viewers also ask for the electric auto.
- The Gemini voice limit is shared with the other session: it ran out after 7 of ours today.
- **EP31 auto fare at 24.3 h (1 Jan, 6:08 PM IST): 41,803 views, 595 likes, 20 comments: the best video so far (Doomsday ~36k).** Three wheels 16,883 views, 372 likes, 0 comments at 6.1 h. Channel 1,030 subscribers, 662,838 views. The two auto films lift each other: the second went up two hours before the first one's big wave.
- Labels inside a 3D screen: check at full size, not only on the contact sheet. The phone label in EP33 ran past its box and was caught after 1,275 frames (108 redone).

## Film by Rocky: Don't Press It, Part 1 finished (1 Jan 2027)
- out/button_01.mp4, 59.1 s, 43 shots, -10.3 LUFS, at most 1 flash in any second, every spoken word checked against the script. Cover out/button_01_cover.jpg (the button, the finger, DON'T PRESS IT). Captions in growth/january_captions.md. Kept until the owner asks for it.
- Cover words go below the object that tells the story: in the first version the title covered half the button and the finger.
- Scores for all 12 remaining films are written against guessed timing with relative times only (start and end of each line), so they fit as soon as the real voices are cut.
- The Gemini voice limit is shared with the Malayalam channel: agree who records first each day (new allowance 1:30 PM IST).

- **1 Jan 2027, 8:47 PM IST: three wheels (Inside EP2) 47,777 views, 641 likes, 1 comment at 8.7 h; auto fare 48,740 views, 631 likes, 26 comments at 27 h.** Two best starts in a row, both about the auto, in two different series: the topic is what carries them. Idukki dam 876 views, 17 likes at 1.1 h (no subject overlap with the autos). Channel 1,070 subscribers, 701,572 views.

## Film by Rocky: Don't Press It, Part 2 finished (1 Jan 2027)

- `out/button_02.mp4`, 65.2 s, 1565 frames, -10.3 LUFS, true peak -2.0 dBTP, at most 1 flash in any second. Cover `out/button_02_cover.jpg`, captions in `growth/january_captions.md`. Kept until the owner asks for it.
- Speech check: all 37 lines heard as written. The 52 frames the glitch check listed are cuts, waves, falling tears and the dog; 25 of them were looked at beside their neighbours, none broken.
- What works: the twist is shown, not told (height marks on the door go up, Toby's stay at 10), then three quick PROOF shots, then the chest opens. Same picture of the button from Part 1 explains the switch-off.
- Ends on "Until midnight." with a clock already shown, so Part 3 has a deadline from its first second.

- **1 Jan 2027, 9:45 PM IST:** three wheels 60,693 / 743 likes at 9.7 h; auto fare 50,708 / 653 at 27.9 h; Idukki 3,427 / 124 at 2.0 h: like rate 3.6%, the highest of the newest 30 (autos 1.2%). Drivers correct our numbers in the comments (Ape 25 to 27 km a litre): use the cautious figure in trade scripts.

## Film by Rocky: Don't Press It, Part 3 finished (2 Jan 2027 IST)

- `out/button_03.mp4`, 75.6 s, 1815 frames, -10.2 LUFS, true peak -1.7 dBTP, at most 1 flash in any second. Cover and captions ready. The three-part story is complete. Kept until the owner asks for it.
- Speech check: all lines heard as written except three single words a small recogniser guessed wrong ("Noon", "Grandad"; "at midnight" was right on a second listen); the captions show them.
- **Fault found and fixed:** in "Four hundred and six" the moon and stars were missing in 22 of 41 frames. Cause: the sunrise shot hides the night sky with `hide_render`, and the second render process drew that shot before this one. Rule: a shot that hides something must never be the only place that decides it; the set function (`roof`, `hall`, `stomach`) switches everything back on every frame. Fixed in Lost and Found and the pizza film before their render too.
- New check `tools/blender/onoff.py` (runs in `storyfinish.sh`): finds anything that switches on and off for one frame. All eight earlier films were run through it: only blinks, shakes and lamp flickers that are meant to be there.
- `shpost.py` now finishes a frame again when its raw frame is newer. The AAC encoder's noise substitution made single spikes of 2 dB, so it is off (`-aac_pns 0`).

- **1 Jan 2027, 11:56 PM IST:** three wheels 94,246 views / 1,144 likes at 11.9 h (our second biggest video ever, after porotta 275,150); auto fare 54,159 at 30.1 h; Idukki 9,487 / 367 likes at 4.2 h (3.9% like rate); cooker 633. Channel 1,130 subscribers, up 50 in two hours.
- YouTube search, last 10 days: "why" questions about KSRTC and lorries reach 0.5 to 2 million on channels with 1,000 to 5,000 subscribers. So 5 January = why some lorry wheels hang in the air.
- Blender scenes: anything moved inside one shot must be put back at the top of state(); the lorry's diesel tank stayed in the air in every later shot.

## 2 January 2027, 12:35 AM IST: six films ready for a voice (4 to 6 January)
- Waiting only for voice and render: EP34 electric auto, Inside EP6 petrol, EP7 lorry, EP8 power house, EP9 tanker chain, Split EP35 bus against scooter. The free voice allowance (10 a day, shared) is now the limit, not the building.
- The 7 January pair is chosen after the 24 h numbers of three wheels and Idukki (2 January, 10:15 AM), not before. Five of these six films are about vehicles or fuel: if the lorry or tanker starts weakly, put a different subject on 7 January.
- Tried here, to compare at 7 days: a winner question ("scooter or bus?") as the closing line, and a twist that corrects the popular answer (the chain is not the real protection).

## 2 January 2027, 8:22 AM IST: numbers, and a question from the owner

- 1,200 subscribers, 701,572 channel views. Three wheels 167,011 views, 1,954 likes, 15 comments at 20.3 h. Idukki 35,591, 652 likes, 0 comments at 12.6 h. Auto fare 58,537, 726 likes, 28 comments at 38.6 h. Cooker 719, Thums Up 1,208. "Why is this vehicle built like that" and the big dam both beat prices.
- The owner asked about EP35: "the scooter holds 2 people, right?" Right: comparing a full bus with a half-empty scooter is the first hole a viewer finds. The film now answers it itself: 50 x 2 = 100, half of a full bus, and the bus needs 26 people (not 13) to pass it. **Rule: in every comparison, ask what the fair opposite case is and put it in the film.**
- Second riders wear a helmet too (Kerala viewers notice).
- A scene with thousands of separate small objects loaded in over 90 s a process; shared meshes and one merged stone mesh brought it to about 8 s (train10.py).

## Film by Rocky: The Hundred-Year Race, Part 1 finished (2 Jan 2027 IST)

- `out/race_01.mp4`, 62.7 s, 1504 frames, -10.3 LUFS, true peak -1.8 dBTP, at most 2 flashes in any second. Cover `out/race_01_cover.jpg`, captions in `growth/january_captions.md`. Kept until the owner asks for it.
- Speech check: all 48 lines heard as written. All 104 groups of flagged frames were looked at: running, blinks and cuts.
- **Fault found and fixed:** in "every town was already cheering" the sky jumped between white and blue in every second frame (10 flashes a second). `skyfade` (the sky turns into paper) belongs to the sky, not to the shot, so it stayed white in every later shot of that render process. `clear()` in `raceworld.py` now gives every sky its colour back. 42 frames drawn again; "I ran faster" has its blue sky back, and the world coming alive again makes the line stronger.
- `onoff.py` had missed it, because flags and confetti moved at the same time. It now also measures how much of the picture changes for one frame and comes back: more than 12 percent is listed.
- **New test before every render: `python3 tools/blender/<story>0N.py sticky`** sets up every shot in three different orders and lists everything that keeps a value from another shot. It needs no rendering (about 15 to 20 minutes). Race Parts 1 to 3: only the sky.

## Film by Rocky: The Hundred-Year Race, Part 2 finished (2 Jan 2027 IST)

- `out/race_02.mp4`, 61.1 s, 1466 frames, -10.2 LUFS, peak -2.2 dBFS, at most 1 flash in any second. Cover `out/race_02_cover.jpg`, captions in `growth/january_captions.md`. Kept until the owner asks for it.
- Speech check: all 38 lines heard as written. All 107 groups of flagged frames were looked at.
- **Fault found and fixed:** in the storm shot ("So I can't stop") a raindrop right in front of the lens filled a wide strip of the picture for one frame (frame 1190, smaller ones in 1184, 1209, 1214). Part 1 had one too (frame 646, across Kit's face). `raceworld.py` now keeps rain at least 2.8 units away from the camera; both storm shots were drawn again.
- Rule for all weather, confetti and dust: nothing small may pass within about 3 units of the lens. One big blurred strip for a single frame looks like a fault, not like rain.

## 2 January 2027, 10:15 AM IST: 22 h and 14.5 h numbers

- 1,240 subscribers (+40 since 8:22 AM). Three wheels 201,676 views, 2,476 likes, 16 comments at 22.2 h: our second biggest ever after porotta (275,157 in 24 days), and already more likes than porotta. Idukki 42,132, 726 likes, 0 comments at 14.5 h. Auto fare 60,364, 751 likes, 30 comments at 40.5 h.
- Like rate: Idukki 1.7%, three wheels 1.2%, auto fare 1.2%, porotta 0.8%. Two of the last three films with a Malayalam title are above 60,000; the ten price films with English titles before them are mostly 700 to 2,000.
- Idukki has 42,000 views and no comment: it ends on a payoff, without a question. Compare with today's two films, which end on a question.
- Fare check: the cabinet discusses ₹40 on 6 January (mediaoneonline.com, metrovaartha.com); ₹30 and ₹15/km stay right until then. Aravana: 10 tins still in force (sabarimalauptodate.in, January 2027).

## Film by Rocky: The Hundred-Year Race, Part 3 finished (2 Jan 2027 IST)
- out/race_03.mp4 (58.1 s, 1395 frames, -10.2 LUFS, peak -1.4 dBFS, at most 1 flash a second) + out/race_03_cover.jpg; captions in january_captions.md. The whole story (Parts 1 to 3) is ready.
- **Found in the finished film:** the twist is written on the torch ("FIRST PRIZE: A REST"), and nobody could read it: twelve letters in one row wrapped around the metal, and it kept turning. Redone: three short rows, letters spaced by their real width, it turns in, stops, and lights up with a small chime.
- **New rule: words that carry the story must be readable on a phone.** On a round object at most 6 letters a row, the whole line in view for at least 0.8 s, standing still, and clear of the word captions. Look at every shot with words in it at 320 px width before rendering.

## 2 January 2027, 11:30 AM IST: long videos and monetisation (owner asked)

- Rules (YouTube Help 72851 and 12843009, YouTube blog 12 Aug 2026, read through search summaries): until 31 Jan 2027 ad money needs 1,000 subs + 4,000 h (365 days) or 10M Shorts views (90 days); from 1 Feb 8,000 h or 20M. Fan funding tier stays 500 subs + 3 uploads + 3,000 h or 3M Shorts views. **Shorts feed watch time never counts for hours, nor do ads.** Vertical up to 3 minutes is a Short.
- At 4 minutes watched on average: 3,000 h = 45,000 long views, 4,000 h = 60,000, 8,000 h = 120,000.
- Our two long videos (English): Parashurama 5:54, 302 views in 26 days; India-Pakistan 9:40, 55 in 23 days. English on a Malayalam channel, and neither subject is what our viewers came for.
- Malayalam long videos that win: Sharique "Should you buy an EV" 13 min 892,737; "Dark side of discounts" 14 min 1,270,510; JR Studio "Why so much oil in Arabia" 15 min 368,338; alexplain median 167,161 over 50 long videos. Kerala Business Katha (3,730 subs): Nesto vs LuLu 7 min 672,850 and Dileep 435,341, but 0.2% likes and most of its other long videos at 1,000 to 15,000: possibly promoted, don't copy its numbers as a promise.
- Proposal: one horizontal Malayalam long video of 8 to 10 minutes each Sunday, grown out of a Short that already won, linked from that Short as Related video. First: Idukki dam, the full story (10 January). Next: auto, porotta.

- **Words check on the twelve films still to render (2 Jan):** every shot with words drawn at 320 px. Fixed: Lost and Found's Rule 1 sign cut off at both edges and labels over their borders (labels now shrink to fit), the two labels under the caption, "SOAP" pink on pink behind a black bubble (two glass bubbles behind each other render black: keep them in separate lanes), the gravity dial losing "EVERYONE" at the edge. Order test: two leftovers fixed (Lost 1: the hall stayed shifted; Gravity 3: the hand stayed tilted); all twelve pass.

## 2 Jan 2027, 12:10 PM: how the first Malayalam long video is built (Idukki, for Sunday 10 January)
- Why: watch hours count only from long videos, and Idukki is our proven subject (Short: 42,132 views, 726 likes in 14.5 h).
- Shape: 7 chapters with a name and number in the corner, a new picture every 5 s on average (80 shots in about 7 minutes), one human thread from the first 12 seconds to the last line.
- The strongest finds came from the third round of searching (the shorter dam next door used 3.5 times more concrete; the town Vairamani under the lake). Search until the story has a proof and a person, not only numbers.
- Music changes with the chapter (`"sections"` in tools/audio.py). Cover helper: `tools/longthumb.py`.

## 2 Jan 2027, 11:59 AM: a fresh news story replaces a plain "how it works"
- The air brake film became the story of KSRTC conductor M P Pinki (honoured at the New Year): person first, machine second. Compare its average watched with the machine-only Inside films after 7 days.
- New reusable set: a falling hill road with bank, drain and valley, a woman conductor in khaki, an opened drum brake with air chamber and spring (tools/blender/brake11.py).
- 2 Jan 2027: voices for Lost and Found and If I'm Late, I'm the Pizza recorded. Lessons: (1) the lighter voice model (own daily allowance) is good enough for a lead: every word right and the same pitch range as the main model; keep the directions short, a long one with a comma was twice read aloud. (2) A sung line must be sung: ask for "four long held notes, he does not speak", then tools/blender/singfix.py puts it on the exact notes of the film's tune. (3) Listen to the finished MIX with speech recognition, not only the voice: glass hits, a train and a stamp had hidden "I screamed", "He slipped" and "Found". (4) A giant pitched to 0.72 is hard to follow; 0.80 with more presence still sounds huge.


## 2 Jan 2027, 1:40 PM: numbers, seven voices, and a film that answers a comment
- Channel 900,740 views, 1,290 subscribers (1,240 at 10:15 AM). Three wheels 279,124 views at 26 h (our biggest), auto fare 64,789 at 44 h, Idukki 56,564 at 18 h, aravana 418 at 1 h.
- Seven voices recorded in Charon, one take each, all words right. tools/fillcues.py now puts real cue times into ev.json.
- YouTube search: a 1,670-subscriber channel got 147,015 views with "how does a snake boat drain its water" (Kerala thing + "how"). Our own version of a boat idea is worth a look later in January.
- The top comment on the three-wheel film (23 likes) corrects us: autos with a steering wheel exist. EP12 answers it. Rule: read the comments of a flying film the same day; the best next idea and the mistakes are both there.
- Mistake to avoid: "an auto has no steering wheel" was said about every auto. Say "most" unless it is true for all.

## 2 Jan 2027, 2:37 PM: aravana's start (owner worried)
- Aravana 819 views, 14 likes, 0 comments at 1.5 h. Three wheels had 945 / 17 at 1.6 h, so the same start; Idukki was faster (3,427 / 124 at 2.0 h). Auto fare had only 2,559 at 17 h and jumped between 20 and 24 h. Judge at 6 h and 24 h, not before.
- Three wheels 294,486 / 3,319 at 26.5 h, Idukki 60,819 / 819 at 18.9 h. 1,310 subscribers.
- If it ends weak, the likely reasons to test: a slow factory story, no vehicle, and the answer ("the cooling rooms") comes after 50 s.

## 2 Jan 2027, 4:10 PM: first hot-topic check (tools/hotnow.py)
- Hot: the Gulf crisis, 15x to 60x above normal on 24 News, MediaOne, Asianet and Manorama ("check-in stopped at Dubai" 162,561 in 7 h; "stuck at Karipur" 61,707 in 6 h). Everybody shows the cancellations, we saw nobody explain the refund, so HOT 1 does (§100, 3 January 1:30 PM). No war pictures.
- Also seen: a bus-manners clip (60,020 in 3 h) and railway reservation changes (121,531 in 7 h): possible split or explainer topics.
- Test: does a same-day news explainer beat a planned film? Compare HOT 1 with EP34 at 24 h and 7 d.
- 2 Jan 2027, 6:15 PM: three wheels 360,709 views at 30 h and still climbing, Idukki 75,933 at 22 h, auto fare 69,058 at 48 h, aravana 2,028 at 5 h (3.2% likes, our usual level in views). Subscribers 1,360. The three big films are all "why is this Kerala thing built or priced like that", told about an object people see every day. Next one in that line: why a JCB lifts its own wheels (§101).
- 2 Jan 2027, 7:00 PM: aravana 2,388 views / 80 likes at 5.9 h (3.4% likes). Same age: three wheels 16,883/372 at 6.1 h; Idukki 9,487/367 at 4.2 h. So about 7 times slower than three wheels, but ahead of the auto fare film, which had only 2,559 at 17 h before jumping to 41,803 at 24 h. Viewers who see it like it as much as the winners' early viewers did (2.2% and 3.9%); YouTube is just showing it to fewer people. It is a festival rule, not an object people see every day. Decision: no more festival-rule films this month unless the subject is hot that day; judge aravana at 24 h and 7 d. Three wheels 369,284 at 30.5 h, Idukki 77,496, subscribers 1,370.

## 2 Jan 2027, 10:30 PM: check people at full size
- Pinki (EP11) passed every automatic check, yet at full size the trouser legs ended in points above loose shoes, in the closing close-up. Cause: `loft()` smooths open ends, so a tube shrinks at its last section. Fix: repeat the last section two or three times close together. Fixed in `brake11.py` and `long03.py`; the five shots with the figure are rendered again.
- New rule: after every render, look at one full-size frame of every person, not only the contact sheet.
- To do before the long Idukki render: brighten the forest shots ("kol", "guide", about 37-44 s); they look too dark.
- No official cause of the bus's brake failure found on 2 Jan; the film's wording stands.

## 3 Jan 2027, 1:45 AM: the plan changed on the numbers (owner asked)
- Channel 1,140,908 views, 1,460 subscribers (900,740 and 1,290 twelve hours earlier). Three wheels 457,977 at 38 h, Idukki 88,061 at 30 h, auto fare 76,410 at 56 h, **aravana 27,360 at 13 h** (2,388 at 6 h), meter film 1,790 at 4 h (2.4% likes, 7 comments in 4 h, viewers telling what they paid).
- I was wrong at 7 PM about aravana: it jumped after 6 h like the auto fare film did. Rule again: no verdict before 24 h. A Kerala subject with a "why" works too; it need not be a vehicle.
- Every film since the Malayalam "why" titles (31 Dec evening) that is older than 12 h passed 27,000. The ten price films from 21 to 30 December got about 950 to 3,300. So: plain price films leave the plan (recharge, 80% OFF); price films about a vehicle on the road stay (electric auto, bus against scooter).
- The steering-wheel comment has 40 likes now: EP12 moves to 4 January.
