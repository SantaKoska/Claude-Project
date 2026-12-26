# Split EP26 "ഒരു രൂപയുടെ കണക്ക്": where ₹20 of a 1-litre water bottle goes

First episode under the 26 Dec rules (porotta mould only, hook ≥ 75, 40-55 s). Owner: "Go for the water bottle video". The cheapest daily buy every Keralite makes, with an argument (₹20 for water) and a Kerala twist (the ₹13 cap). Generic bottle, no brand. Waiting on the owner's phone photo for the cover.
Voice: Gemini TTS, Charon, plain, four takes (pitch 111 / 122 / 124 / 108 Hz; take 1 floor −57 dB, denoised to −80; STT word for word) -> `audio/water_gemini.wav` (51.9 s; synced 54.1 s). Page `split26.html` from `build/mk_water.py` + `build/water_ep.js`.

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| Your ₹20 water bottle: the water inside costs almost nothing. | **76.4 STRONG (chosen)** |
| Kerala once capped bottled water at ₹13. Today you pay ₹20. What happened? | 52.0 |
| Your ₹20 water bottle: the government's own factory sells the same litre for just ₹6. | 49.4 |

## Voice text

```
ഇരുപത് രൂപയുടെ ഒരു കുപ്പിവെള്ളം. അതിലെ ഒരു ലിറ്റർ വെള്ളത്തിന്, നമ്മുടെ വാട്ടർ അതോറിറ്റി വാങ്ങുന്നത്, രണ്ട് പൈസ പോലുമില്ല! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
ശുദ്ധീകരിച്ച്, കുപ്പിയും അടപ്പും ജിഎസ്ടിയും അടക്കം, ഫാക്ടറിയിൽ നിന്ന് ഇറങ്ങുമ്പോൾ, ഏകദേശം ആറ് രൂപ. സർക്കാരിന്റെ സ്വന്തം ഹില്ലി അക്വാ പ്ലാന്റിന്റെ നിരക്കും, ഇത്രയേ ഉള്ളൂ. ലോറിയും വിതരണക്കാരനും, രണ്ട് രൂപ. ബാക്കി പന്ത്രണ്ട് രൂപ, കടയ്ക്ക്.
ഇനി, ഒരു കൗതുകം. രണ്ടായിരത്തി ഇരുപതിൽ, കേരളം കുപ്പിവെള്ളത്തിന്, പരമാവധി വില പതിമൂന്ന് രൂപയാക്കി. പക്ഷേ, ഹൈക്കോടതി അത് സ്റ്റേ ചെയ്തു. വില, വീണ്ടും ഇരുപതിലേക്ക്.
അതായത്, ഒരു കുപ്പിയിൽ, ഉണ്ടാക്കിയ ഫാക്ടറിയുടെ ഇരട്ടി, കടയ്ക്ക്. കടയുടെ ഫ്രിഡ്ജും കറന്റും വാടകയും, ഇതിൽ നിന്നാണ്. ഇരുപത് രൂപയുടെ കുപ്പി... വെള്ളത്തിന്, രണ്ട് പൈസ പോലുമില്ല.
```

## Our calculation (example: a ₹20, 1-litre bottle at a Kerala shop)

| part | ₹ | how |
| --- | --- | --- |
| The water itself | < 0.02 | KWA domestic minimum: 5,000 L for ₹72.05 (2023 revision) = 1.44 paise a litre; a comparison, since bottlers draw and treat their own water |
| Factory price (bottle, cap, label, treatment, GST) | ≈ 6 | Hilly Aqua (KIIDC, state-owned) ex-factory ₹5.98 incl. GST per 1 L (KIIDC EOI, Feb 2026, via search summary); private plants ₹4.80-5.50 to distributors (2026 plant-cost guide) |
| Lorry + distributor | ≈ 2 | distributor margin ~6-10% on 1 L PET (dealer guide) plus transport; our estimate |
| Shop | ≈ 12 | the rest of the MRP: buys at ≈ ₹8, sells at ₹20 (retail margins on water reported up to 243%; an older breakdown gives ~₹9 to the retailer); covers fridge, power, rent |

Payoff: the shop's ₹12 ≈ 2× the factory's ₹6.

## Facts and sources

- ₹13 cap, March 2020 (drinking water brought under the Essential Articles Control Act); the High Court stayed it, and prices went to ₹20 (Kerala Kaumudi) https://keralakaumudi.com/en/news/news.php?id=711085&u=price-of-bottled-water-unjustly-increased-to-rs-20-following-hc-stay-711085 ; (The Logical Indian) https://thelogicalindian.com/kerala-bottled-drinking-water-19729/
- Hilly Aqua ex-factory ₹5.98 incl. GST per 1 L bottle (KIIDC EOI, Feb 2026) http://kiidc.kerala.gov.in/wp-content/uploads/2026/02/EOI-Feb-2026-.pdf ; Hilly Aqua MRP ₹15, ₹10 at jail outlets and ration shops (Kerala Kaumudi editorial) https://keralakaumudi.com/en/news/editorial/editorial/kerala-governments-bottled-water-success-story-1523084
- ₹20 a litre after packaging costs jumped 70% (Bisleri CEO to Reuters, Mar 2026) https://www.marketscreener.com/news/iran-crisis-lifts-india-bottled-water-prices-erasing-modi-tax-cut-gains-ce7e5eded88bf72c
- KWA minimum ₹72.05 for 5,000 L (TNM) https://www.thenewsminute.com/kerala/kerala-water-authority-issues-revised-water-tariff-rates-details-173007
- Margins: distributor 6-10% on 1 L PET https://costguide.in/planning-a-bottled-water-dealership-aquafina-cost-explained/ ; private ex-factory ₹4.80-5.50 https://mineralwaterbusiness.com/blog/mineral-water-plant-cost-in-india-2026-turnkey-pricing ; retail margins 23-243% across 31 brands (older study) https://www.scribd.com/doc/236951725/Precios-Agua-1ltr-1

## Accuracy notes

- The KIIDC ₹5.98 comes from a search summary of the tender PDF; kiidc.kerala.gov.in did not load here. Re-check before reposting.
- "Water < 2 paise" uses the KWA domestic minimum slab as a comparison (higher slabs cost more; bottlers use their own sources). Said as "നമ്മുടെ വാട്ടർ അതോറിറ്റി വാങ്ങുന്നത്".
- The ₹2 / ₹12 split between distributor and shop is our estimate; shop margins vary with brand and location. The shop's fridge, power and rent are named on screen and in the voice, so it doesn't read as an accusation.
- GST rate is not stated (the Sept 2025 cut to 5% covers 20 L jars; the 1 L rate wasn't confirmed).
