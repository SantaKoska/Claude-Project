# അന്നും ഇന്നും (Then vs Now): the series look

**Owner's pick (15 Dec 2026), after the six-style sampler (`out/style_tests/then_vs_now_styles.mp4`, `then_styles.html`):** style 1 Archive split, style 3 Retro poster and style 5 Editorial data. EP1's 3D gold-scale look was "very odd, no aesthetic"; don't use it again for this series.

## One episode, three looks, each with a job
| Part of the episode | Look | Why |
| --- | --- | --- |
| Hook (0-3 s) | **Retro poster**: mustard sunburst, giant condensed year in black with an offset print shadow, a brick-red strip with the punch line, a rubber stamp | loud, bright first frame; reads as "old India" in one glance |
| The comparison (then vs now) | **Archive split**: the screen cut in half, top = cream paper with grain, an italic serif year and the old object; bottom = clean cool white, a bold condensed year and the new object; a rust line and the "അന്നും · ഇന്നും" badge on the seam | the series name as a picture; every then/now pair sits in the same place |
| The numbers, twist and payoff | **Editorial data**: near-black with a faint grid, one saffron accent, a line chart drawing itself, a big counter (e.g. "790×"), a small source line | numbers look credible and premium, not cartoon |
| Callback | back to the **Archive split**, the old object now stamped with the answer | closes the loop with the opening look |

## Fixed parts
- Fonts: Oswald (condensed numbers), Cormorant Garamond italic (old years, "then" side), Baloo Chettan 2 / Anek (Malayalam), Cinzel only for small caps labels.
- Palette: cream #EFE3C8, ink #2B2118, rust #B5452B; teal #0E5E6F (now side); mustard #F2B632, brick #C8402B, poster black #1B1B1B; editorial black #0D0F12, saffron #FF9F1C, off-white #F4F1EA, grey #8A93A0.
- Cuts between looks: a fast slide or a hard cut on a beat, not a fade.
- Same rules as every reel: no captions, no CTA, sourced numbers with "OUR CALCULATION" lines, text out of the top 230 px, bottom 400 px and right 140 px.
- Build from `then_styles.html` (scenes s1, s3, s5); keep `window.seek = t => { tl.seek(t); }` (returning the timeline hangs the renderer).
