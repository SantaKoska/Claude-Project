# info.inmalayalam reels: house rules

Malayalam-narrated 9:16 reels built in code (SVG + GSAP, time-only render, Playwright frames, ffmpeg). Read these before any script or video work.

## Storytelling: our way (owner's rule)

Every script uses the table-tennis pattern (see `.claude/skills/story-script/SKILL.md`, "OUR WAY"):
small cause -> giant effect stated in the first breath, then how (year, place, person, problem, rising beats), a silence beat, one surprise twist, payoff and a callback to the hook.
Example hook: "ഒരു പയ്യൻ ബസ് മാറിക്കയറി... ആ ഒരു തെറ്റ്, ലോകത്തിലെ രണ്ട് വൻശക്തികളെ വീണ്ടും അടുപ്പിച്ചു!"

Exception: the **Kerala Yatra** travel series uses a calm narrator/navigator style instead (how we get there, what we see, why it matters, one tip), not the hook-twist pattern. Rules in the `kerala-yatra` skill (`.claude/skills/kerala-yatra/SKILL.md`): real satellite maps (NASA Blue Marble, Sentinel-2), India's official boundary (datameet, Survey of India), all 14 districts outlined, a traveller marker on a blue navigation line, photo pop-ups at each stop.

Second exception: the **split series** ("ഒരു രൂപയുടെ കണക്ക്", from 25 Nov 2026) splits the price of an everyday thing (a ₹15 tea, a ticket, a litre of petrol) into its real costs: a real 3D object separates into labelled cost layers while a coin stack shrinks to the seller's profit. Hook = the price everyone knows, twist = the surprising part, payoff = what the seller keeps and the break-even volume. One example business, our own calculation from sourced prices, "EXAMPLE · APPROX." on screen, no advice or income promises; scripts in `growth/split_NN_<topic>_script.md`. **Look (owner, 26 Nov 2026):** the clean business-breakdown pattern he shared, in our own art: white tile wall, lime highlight-bar titles, navy info cards and "+ item ₹price" pills, (the navy karaoke caption box is dropped from 9 Dec 2026: no on-screen captions), one credited real photo in a white frame, slide transitions. Polished flat vector illustration is allowed for this series. See `growth/split_01_chaya_visual_plan.md`.

**Daily plan (owner, 25 Nov 2026):** three series. Every day one Kerala Yatra (1 PM) plus one more reel (7:30 PM): a news explainer when the news is trending hard, otherwise a split episode. Details in `growth/posting_strategy.md`.
**Two a day confirmed (owner, 31 Dec 2026):** 1 PM a split episode, 7:30 PM an Inside (അകത്ത്) film; Kerala Yatra only when the owner asks.

## Every video (owner, 28 Nov 2026)

Run the growth checklist in `growth/growth_playbook.md` for every video: topic gate, 3 hooks scored with the `virality` skill (hookscore) and judged against our own winners (Doomsday ~36k, gold ~32k, tea 6k likes in a day), `yt-package` title + cover lint, ig-caption rules with exactly 5 hashtags by job, the best voice and a series-fitting sound mix ("audio skills"), and a 24 h / 7 d stats entry plus `yt-retention` after posting.

## Workflow (owner, 29 Nov 2026)

**No script approval needed (owner, 1 Jan 2027):** "After one video is created, go for the next video. No need to take a confirmation from my side." Choose the topic, write, record and build without asking, one video after another. This covers making videos only: uploading, editing, commenting or deleting on the channel still needs the owner's yes for that exact video.

**Keep making videos through January (owner, 2 Jan 2027):** don't stop between videos and don't ask for approval of topics or scripts. Keep a stock of finished films in `out/` and their captions in `growth/captions.md`, listed in order in `growth/january_malayalam_plan.md`. When the owner asks "which video today?", send that day's video and its captions, after rechecking any fact that can change. Topics come from our numbers, YouTube and the trends of that week.

**Hot topic first (owner, 2 Jan 2027):** every morning at about 5 AM IST, and whenever the owner asks for the 1:30 PM video, run `python3 tools/hotnow.py 30` (about 45 free-tier units) and check today's news. If a subject is clearly hot (about 10x a channel's normal, or on 3 or more channels), touches Malayalis and can be explained with facts from two sources, make that film at once for 1:30 PM; the planned film moves to the next free slot. No hot subject = the planned film. War, deaths, religion, courts and party politics: only a useful neutral explainer, never shock or rumours. Keep two voice requests unused every day for this (the limit resets at 1:30 PM IST). The first daily slot is now 1:30 PM.

**Before every video (owner, 1 Jan 2027):** study the channel and YouTube first, then choose. Run `python3 tools/beforevideo.py "search words"` (our newest 30 with like rate, then what Malayalam viewers watch; at most 3 searches a day), read Windsor for subscribers gained and average watched, and write a "Why this video" section in the script file: which of our numbers and which outside video say it can bring views and subscribers. No clear reason = pick another topic.

Script first. The owner generates the narration in **ElevenLabs** (Adam-style male narrator, as for Parts 1-2) and sends the MP3; once it arrives, do everything in one go: sync **without re-cutting the audio** (`phraseGap`/`sentenceGap` 10, no `holdAfter`; the video follows the voice, the voice is never re-timed), build, check frames and shake (stride check), render, verify and deliver. After every render, render.js runs `tools/glitchscan.py` and re-shoots every flagged frame on a fresh page (a frame that differs is a real glitch and gets replaced; one that matches was just motion, e.g. slides). Check its "glitch check" line. Check every phrase's synced duration against its text length (~15-20 chars/s) and fix mis-assigned islands by hand.
OmniVoice (k2-fsa, one take, cloned) was tried on 28-29 Nov and rejected: flat, no pauses at full stops, artificial next to ElevenLabs. Don't use it for narration again unless the owner asks.

**Satisfying series** (silent channel, owner 2 Dec 2026): physics/visual "satisfying" videos (rings escape, Galton board, blossom tree), built from a direction sheet first (camera, order, beat, light, sound per shot). **No title or explanation on screen while it plays**: the viewer must wonder what is happening; counters are fine; the meaning is revealed only at the end as the payoff. No stick man in these. Use the `satisfying` skill (`.claude/skills/satisfying/`: 12 research-based rules, timeline template, a 24-point score before building; sources in references.md; full report in growth/satisfying_research.html).

**Film by Rocky production (owner, 1 Jan 2027):** make the planned films one after another (`growth/january_plan.md`), starting the next one as soon as one is finished, without asking for permission. Keep every finished film and cover in `out/` and its captions in `growth/january_captions.md`; hand over the video and captions when the owner asks for that one.

**Delivery (owner, 2 Dec 2026):** every time a video is delivered, give in the same reply a YouTube Shorts caption (title + description with hashtags) and an Instagram caption with exactly 5 hashtags, each in its own code block so it can be copied in one tap. Also save them in the series' caption file.

## Quality bar (owner, 19 Nov 2026)

The watch anatomy test (`out/watch_anatomy_test.mp4`, `anatomy_lab.html`) is the standard every future reel is judged against. The owner's words: clarity, quality and cinematic camera movement "mean a lot for the viewers" and grow views and subscribers.

- Classy, premium-looking shots first: real 3D with micro-textured materials, bevels, reflections, ambient occlusion, soft depth of field. Never flat or "2D-feeling" objects.
- Whenever a topic has a physical object, show its anatomy so people look deeper: the whole object, then it separating into labelled parts, still working, then snapping back.
- Cinematic camera: slow orbits, push-ins, rises to a 3/4 view, light sweeping across surfaces. Nothing static.
- Check frames for clarity before every render: readable labels, no haze, nothing cut off.
- When a script or voice arrives, run the `visual-research` skill first: search GitHub for skills and repos that fit this topic, choose the 3D approach and the cinematic shot for every line, save `growth/<topic>_visual_plan.md`, then build. Never cartoon-looking: real materials, real light, real proportions, so viewers think "wow".

## Other rules

- **No on-screen subtitles (owner, 9 Dec 2026):** from EP11 onwards, never write the narration on screen as Malayalam captions (no word-by-word karaoke caption box, in any series). The voice carries the words; screen text is only titles, cards, chips, labels and numbers. Drop the captions block when copying an older page. **Exception (owner, 31 Dec 2026):** the English story channel "Film by Rocky" does show the spoken words, one to three at a time with the key word coloured (from The Boy With No Shadow EP1).
- No calls to action anywhere (no follow, like, comment or share asks). **A closing question is allowed (owner, 31 Dec 2026):** end the voice with one real question about the topic ("how many tins would you give each person?"), but never ask anyone to comment, and never "tell us".
- Research first, keep sources, never invent facts, people or dialogue (`growth/<topic>_script.md` holds sources and accuracy notes).
- 35-45 s. Bright first frame, big hook card for 0-3 s (`growth/log.md` has the numbers behind this).
- Visuals: `.claude/skills/reel-visuals/SKILL.md` (kinetic hook, cinematic camera, parallax, India/Kerala map kit, 3D-shaded people with object interaction). The low-poly night 3D style was rejected; don't use it. For machines and "how it works" reels use the installed `teardown` (real 3D) and `anatomy` (isometric exploded) skills; `hyperframes` for ready-made blocks (never run its telemetry).
- Every "how it works" reel needs a real 3D exploded anatomy shot (the object separating into its parts, labelled): `lib/anatomy3d.js` + a model like `lib/watch_anatomy.js` (see reel-visuals section 8). No 2D drawings of the object itself.
- Text stays out of the top 230 px, bottom 400 px and right 140 px. Master about -10 LUFS.
- Read `growth/log.md` before every script and add new insights to it.
- Posting: `growth/posting_strategy.md` (7:30 PM IST weekdays, 5 hashtags max on Instagram, keyword-first YouTube titles, bilingual captions: English hook + Malayalam line + keywords).
