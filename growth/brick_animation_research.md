# Toy-brick ("LEGO-type") stop-motion animation: research (27 Dec 2026)

Owner (27 Dec): the real-3D mannequin look of TEN TON BLADE Part 1 "is not good"; the previous drawn style was better. Asked for a LEGO-type animation skill and repo.

## Test result
`growth/brick_look_test.png` (rendered here with `lib/brickkit.js` + `brick_lab.html`, three.js in our headless Chromium):
studded plastic bricks, our own blocky figures with printed faces and moods, brick-built pines with snow plates, snow as little round plates, the ten-ton blade built from dark bricks with a gold guard, a tilt-shift macro lens, time on twos.

## What makes brick animation read as real (brickfilm craft)
1. **Time on twos:** 12 poses a second, held for 2 frames (the classic brickfilm/stop-motion rate). Our `onTwos(t)`.
2. **Real plastic:** glossy clearcoat, soft reflections of a studio room, rounded bevels on every brick, studs everywhere (the eye checks studs first).
3. **Tabletop miniature:** a tilt-shift macro lens (sharp band, soft top and bottom), soft key light with contact shadows, a little grain.
4. **Poses, not motion:** strong key poses held 3-6 frames; small hops; faces swapped per emotion (printed faces: calm, angry, sad).
5. **Effects built from pieces:** snow = round white plates, fire = orange/yellow transparent pieces, blood = small dark-red round plates (keeps it toy-like, not gory).

## Skills and repos
- **fournarin/claymation** (MIT, three.js, Claude Code skill): stop-motion rules (twos, "boil", poses and holds, loops), set, light and macro-lens guidance, headless rendering. We reuse its lens (`lib/claypost.js`, unchanged, credited) and its motion rules; our kit swaps clay for plastic bricks.
- **three.js LDrawLoader** + the LDraw parts library (CC BY 2.0): loads real brick-CAD models. NOT used for figures: LDraw minifigures copy the trademarked LEGO minifigure. Fine for generic bricks if ever needed.
- **omer-metin/skills-for-antigravity: voxel-art** (Apache-2.0): voxel / MagicaVoxel workflow notes; a voxel style is an alternative if we want even simpler shapes.
- **cth9191/animate** (MIT): story grammar + review checks, still useful for pacing.

## Legal care (important for a monetised page)
- LEGO's help page says its brand names, logos and trademarks, explicitly including the 2x4 brick and the LEGO minifigure, may not be used for commercial purposes. (lego.com, "Using LEGO products for personal projects"; Fair Play policy.)
- So: our figures are our own design (cube head, tapered block torso, mitten hands; not the minifig's cylinder head, C-hands or proportions), no LEGO logo on any stud, never the word "LEGO" in titles, captions or hashtags. Use "brick animation", "brickfilm", "toy brick story".
- Not legal advice; if the page grows big, a short check with an IP lawyer is cheap insurance.

## Next
Rebuild TEN TON BLADE Part 1 in this brick look with the same voice (audio/blade_01.mp3) and the same shot list.

## Update (27 Dec 2026): owner wants the blocky-avatar movie look, not studded bricks
Reference: a blocky-avatar sword story reel (82.8K likes): smooth plastic cube characters with painted big-eye faces and chunky spiky hair,
bright saturated low-poly world (cone pines with snow tiers, faceted mountains, aurora / sunset gradient skies), a glowing rune sword,
game-style record cards ("SWORD LENGTH 70 km", "DAY 3"), smooth (not stop-motion) motion, low and wide hero cameras.
Built: `lib/blockkit.js` (Avatar with moods calm/angry/sad/shock/flat, beard, hood, scarf, cloak; runeBlade; hills, pine, blobTree, mountain,
crystal, skyDome with aurora + stars, snowfall; Stage with bloom + grade) and `block_lab.html`; test frame `growth/block_look_test.png`.
Keep it generic: our own avatars, never a game platform's name, logo or copied avatar items in titles, captions or hashtags.
