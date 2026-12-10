# Visual plan: Long video 02, India and Pakistan (16:9, 1920x1080, ~9:40)

## The look
A serious history documentary: real archival photographs (public domain on Wikimedia Commons, mostly PD-India / PD-Pakistan / US government) brought to life as **2.5D depth-parallax shots** (Depth Anything V2 Small, as in long 01), in a warm black-and-white grade with film grain. Between them, a **real satellite map of South Asia** (NASA Blue Marble NG; Sentinel-2 cloudless for Kashmir) shown as a tilted, lit 3D slab, with real borders drawn on it from data: the Radcliffe Line (Punjab and Bengal), the Line of Control, Pakistan and Bangladesh outlines, India's official boundary (datameet), and the six Indus rivers (Natural Earth 10m). Titles in Oswald (condensed, documentary), subtitles in Cormorant italic, gold accent. **No narration captions on screen** (owner rule, 9 Dec 2026): only titles, dates, labels and numbers.

## Research (9 Dec 2026)
| source | licence | decision |
| --- | --- | --- |
| Depth Anything V2 Small (already used in long 01) | Apache-2.0 | **use**: one depth map per photo |
| world-atlas 2.0.2 (Natural Earth 1:10m countries) via npm | ISC, data public domain | **use**: Radcliffe Line = shared India-Pakistan arcs 29.9-32.9°N and India-Bangladesh arcs; LoC = shared arcs north of 32.8°N (Natural Earth shows de facto lines) |
| Natural Earth 10m rivers v5.1.2 | public domain | **use**: Indus, Jhelum, Chenab, Ravi, Beas, Sutlej |
| datameet India official boundary | CC0 | **use**: India's outline (Survey of India boundary) |
| NASA GIBS Blue Marble NG / EOX Sentinel-2 cloudless 2016 | PD / CC BY 4.0 | **use**: base maps (credit in description) |
| Oswald (fontsource via npm) | OFL | **use**: titles and numbers |
| jsDelivr CDN | (blocked by the network policy) | skipped; npm and GitHub raw used instead |

## Map rules (sensitive topic)
- India's outline always follows the official boundary; the LoC is drawn as a dashed line labelled "LINE OF CONTROL"; the other side is called "Pakistan-administered Kashmir", as in the script.
- Strike arcs in 2025 are schematic (direction only, no claimed targets or numbers), labelled "India says" / "Pakistan says" where the voice attributes.

## Shot list (by voice line)
| ch | lines | shot |
| --- | --- | --- |
| hook | "Two days after India became free…" | black → tilted night map of the subcontinent; the Radcliffe Line glows white-hot; date chips 15 AUG 1947 → 17 AUG 1947 |
| hook | five weeks / 78 years / four wars / two nuclear armies / never at peace | "5 WEEKS" counter as the line draws; "78 YEARS"; four year chips 1947 · 1965 · 1971 · 1999; Pokhran and Chagai pulse; the LoC flickers |
| hook | "So how did one country become two?" | title card INDIA · PAKISTAN, subtitle "From Partition to the last war" |
| I | British rule, side by side, who would hold power | archival street/crowd photos, push-ins; label HINDUS · MUSLIMS · SIKHS |
| I | Congress / Muslim League / Lahore 1940 | Gandhi–Nehru and Jinnah photos with name pins; map pin Lahore, Muslim-majority regions glow |
| I | 1946 mission failed, Direct Action Day | "1946" card with FAILED stamp; Calcutta photo; red pulses spread Calcutta → Bihar → Punjab |
| I | Mountbatten brings the date forward | Mountbatten photo; date card JUNE 1948 struck through → AUGUST 1947 |
| I | Radcliffe, five weeks, old maps | map: Punjab and Bengal highlighted, "CYRIL RADCLIFFE · never been to India", calendar 8 JULY → five-week bar, pencil lines sketching across Punjab |
| I | 14/15 August, celebrations, "the border was still a secret" | celebration photo; then **silence beat**: black, one line of text |
| II | 17 August: the line made public (twist) | the 3D map: the Radcliffe Line draws across Punjab, then Bengal |
| II | villages on the wrong side, the migration | streams of light particles cross Punjab both ways; refugee column / train photos; counters 10–20 MILLION and 200,000 – 2,000,000 |
| III | Kashmir, Hari Singh, tribesmen, accession, Srinagar | zoom into Kashmir (Sentinel-2); portrait of Hari Singh; red arrows toward Srinagar; "INSTRUMENT OF ACCESSION · 26 OCT 1947"; airlift arc Delhi → Srinagar; troops photo |
| III | UN ceasefire, two thirds / one third, both claim all | the ceasefire line draws (dashed); the two sides tint; "BOTH CLAIM ALL OF IT" |
| IV | rivers, the treaty, east/west rivers | the six rivers flow in blue from the mountains to the sea; eastern three tint to India's gold, western three to Pakistan's green; treaty photo |
| IV | 1965: Gibraltar, tanks, Lahore, Tashkent | arrows across the ceasefire line; tank photo; arrow toward Lahore; "17 DAYS"; Tashkent photo, dim grade for Shastri's death |
| V | two wings, 1970 election, crackdown, refugees, 13-day war, surrender, Simla | map: West and East Pakistan glow with a "1,600 KM" span; refugee arrows; air-strike pulses; arrows to Dhaka; the surrender photo; "93,000"; Bangladesh tints green; Simla photo; the LoC label appears |
| VI | Siachen, the bomb, Lahore bus, Kargil | Siachen glacier photo + pin "6,000 M+"; Pokhran and Chagai shockwave rings; Lahore photo; Kargil peaks on the tilted Sentinel-2 map, "527" |
| VII | Parliament, Mumbai, Uri, Pulwama, Balakot, Abhinandan, Article 370 | photos and map pins with dates; arcs across the LoC and to Balakot; J&K outline highlights for Article 370 |
| VIII | Pahalgam, treaty in abeyance, Sindoor, four days, ceasefire | meadow photo, "22 APRIL 2025 · 26 KILLED"; rivers dim; night map with schematic arcs both ways, operation names; "10 MAY 2025 · CEASEFIRE"; "THE LAST WAR. SO FAR." |
| IX | still not ended, navies, LoC, callback | Arabian Sea pin "SEPT 2026"; Wagah/LoC photo; the opening map again, the line glowing, slow pull-out; "ONE LINE" and fade |

## Sound
Low drone and soft pulse (audio.py "dark"), hits on dates, a heartbeat for the silence beat, rising under the war chapters, dropping out for Partition's human cost and the callback. Master -14 LUFS for long-form (as long 01) unless the owner prefers -10.
