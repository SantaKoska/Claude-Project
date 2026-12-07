# Visual plan: Long video 01, Parashurama (16:9, 1920x1080)

## The look
Real, painterly and cinematic, never cartoon: centuries-old Indian paintings and temple sculptures (public domain or CC on Wikimedia Commons) brought to life as **2.5D parallax shots**. Each painting gets a depth map, then a slow camera push-in, orbit or rise moves through it in three.js, with drifting dust, warm light sweeps, smoke or embers in the battle chapters, a film grade and grain. Chapter cards in gold. English karaoke captions at the bottom (navy box, like the series); English version (owner, 6 Dec 2026), Malayalam names in English spelling on the chapter cards. The Kerala finale uses our own real satellite Kerala map.

## GitHub research (searched 6 Dec 2026, sorted by stars)
| repo | stars | licence | decision |
| --- | --- | --- | --- |
| DepthAnything/Depth-Anything-V2 | 9.3k | Apache-2.0 | **Use** (the Small model, ~25M params, runs on CPU through `transformers`): one depth map per painting |
| LiheYoung/Depth-Anything (v1) | 8.3k | Apache-2.0 | skip: V2 is sharper |
| ByteDance-Seed/Depth-Anything-3 | 6.8k | Apache-2.0 | skip for now: heavier; try if V2 depth looks flat |
| BrokenSource/DepthFlow | 1.6k | AGPL-3.0 | skip: AGPL would force us to open-source our pipeline, and it needs a GPU stack. We reuse its idea (depth parallax shader) in our own three.js code |
| sniklaus/3d-ken-burns | 1.6k | research, non-commercial | skip: licence not allowed for a monetised channel |
| pierlj/ken-burns-effect | 56 | MIT | reference only (dolly-zoom math) |

Already installed and reused: `lib/yatra.js` + `lib/maps` (Sentinel-2 Kerala, India boundary) for the Kerala finale and the India locator shots; tools/render.js (needs a 1920x1080 option: one-time change), tools/sync.py, tools/audio.py, glitchscan.

## Art sources (Wikimedia Commons; per-file licence checked before use, credits in the description)
Found 219+ files for "Parashurama", 379+ for "Parasurama", 156+ for "Kartavirya", including:
- *Meeting of Rama and Parashurama*, Mewar Ramayana (British Library, 17th c., public domain) → chapter 7
- *Parashurama killing Kartavirya Arjuna*; *Paraśurāma fighting King Kartavirya Arjuna*; *Viṣṇu as Paraśurāma attacking Kartavirya with the dead Jamadagni and his cow, Sabala*; Wellcome Collection V0050543 (CC BY) → chapters 5-6
- *Parashurama with axe*; Dashavatara temple sculptures (Guntur, Srikurmam) → chapters 2-3
- Statue of Parasurama, Kerala Museum, Edappally; Thiruvallam Sree Parasurama Temple → Kerala finale
- Gokarna and Kanyakumari coast photos → Kerala finale
No film stills, posters or footage from *Ramayana: Part 1* (copyright).

## Shot list
| ch | beat | shot |
| --- | --- | --- |
| 0 | hook: everyone saw him / same face, two avatars | black → a single painted eye of Parashurama, macro push-in on the depth map; then the Mewar "Meeting of Rama and Parashurama" with a slow orbit; gold title "പരശുരാമൻ" |
| 0 | a swapped bowl… 21 times… Kerala | three quick cuts with whip transitions: two bowls (our 3D clay bowls with steam, lib/claypot3d.js style) swapping places; a battle painting with embers; the satellite Kerala coastline lighting up |
| 1 | Richika, Satyavati, the two bowls | 3D: two clay bowls on a sacrificial altar with fire light, slow push; labels "ബ്രാഹ്മണൻ" / "യോദ്ധാവ്"; the bowls slide past each other (the swap) |
| 1 | Jamadagni / Vishvamitra / Rama | a family tree drawn in gold lines over a hermitage painting (Richika → Jamadagni → Rama; Gadhi's queen → Vishvamitra) |
| 2 | the axe from Shiva | Dashavatara sculpture, light sweep across the stone axe; the word "പരശു" burns in |
| 3 | the mother | soft, slow, dim: temple painting with a candle-warm grade; no violence shown |
| 4 | the thousand-armed king, the calf taken | Kartavirya paintings, rise-to-3/4 move; the calf shown in the painting |
| 4 | the fight | the Kartavirya battle painting, fast push-in, camera shake on the beat, embers, red grade |
| 4 | Jamadagni killed / the vow | silence beat: 1 s black, single heartbeat; then the vow line over a slow push on Parashurama's face |
| 4 | 21 times / Samantapanchaka / Kurukshetra | India map (our map kit): a counter 1 → 21 ticks; five red rings at Kurukshetra; label "സമന്തപഞ്ചകം → കുരുക്ഷേത്രം" |
| 5 | the earth to Kashyapa / Mahendra | a slow drone-like push over a mountain photo with fog layers |
| 6 | Mithila, the broken bow, the road back | Mewar Ramayana folio, orbit; the bow of Vishnu glows; arrow streak; "worlds" shatter as light particles |
| 6 | twist: one avatar makes way for the next | split screen: two painted faces (Rama, Parashurama) slide together into one frame; gold text "ഒരേ ദൈവം · രണ്ട് അവതാരങ്ങൾ" |
| 7 | guru of Bhishma, Drona, Karna; the curse; Kurukshetra again | three portrait cards (paintings) in a row; Karna's card cracks; map pin back on Kurukshetra (callback to ch 4) |
| 8 | Kerala from the sea (legend) | the signature shot: real satellite map of the west coast; the camera at Gokarna; an axe arcs south over the sea; the sea "recedes" (a water mask slides west) and Kerala's coastline lights up district by district down to Kanyakumari; on screen "ഐതിഹ്യം · LEGEND" |
| 8 | callback | the bowl, the axe, 21 marks and the Kerala map stack into one last frame; slow fade to black |

## Sound
Low tanpura drone + soft percussion (procedural, our audio.py), building in the battle chapters, dropping to silence for the vow and the twist; whooshes on transitions, one bell for the Kerala reveal. Master about -14 LUFS for long-form YouTube (Shorts stay at -10).

## Build steps
1. render.js: add `W`/`H` (1920x1080) and keep 30 fps; captions placed for 16:9 (bottom 160 px band, out of the YouTube progress bar).
2. Fetch art (tools/commons_fetch.py) and run Depth Anything V2 Small once per image → `build/long01/depth/*.png`.
3. One page `long01.html` with a three.js depth-parallax "painting stage", reused for every shot; chapter cards; the map finale from lib/yatra.js.
4. Sync the three voice parts (joined with 1.2 s gaps, never re-cut inside a part), check stills per chapter, render (~4.5 min ≈ 8,000 frames, about 40 min), glitchscan, mix, verify.
5. Thumbnail 1280x720 + title via `yt-package`.

## As built (6 Dec 2026)
- One page (`long01_src.html` → `tools/long01_build.py page` → `long01.html`): every shot is data (image, camera keyframes in image uv + visible height, rays, embers, grade, titles), rendered as a pure function of t.
- Painting stage: depth-displaced planes (Depth Anything V2 Small), camera framing auto-clamped so no painting edge ever shows (the far plane of the displacement is accounted for).
- Real 3D altar (three.js): two clay bowls of sacred rice with steam and fire light (the swap), reused with five oil lamps for the mother chapter (four go out, the fifth stays: no violence shown), and dimmed under a gold family tree.
- Satellite India map (Kerala Yatra kit imagery): Samantapanchaka/Kurukshetra with five red rings (and the callback for Karna), and the Kerala legend: Gokarna, the thrown axe and a ripple, the coastal strip under "sea" receding north to south while a gold coastline draws to Kanyakumari; "LEGEND" tag throughout.
- Commons search API was rate-limited (429), so no Shiva/Renuka/Karna paintings: those beats use the altar, typography and the paintings we had.
- Render: 1920x1080 30 fps, `SEPARATE=1` (one browser per worker, ~8 fps on 4 cores vs ~1 fps sharing one GPU process); no MSAA; grain added at encode time.
