# Split EP27 "ഒരു രൂപയുടെ കണക്ക്": where ₹50 of a hotel puttu-kadala goes

First episode of the quality reset (owner, 26 Dec: "from next video onwards we need more quality"; 936 subscribers, 638k views). Owner: keep the current voice for now.
Voice: Gemini TTS, Charon, plain, four takes (pitch 117 / 125 / 119 / 128 Hz; take 3 floor −59 dB, denoised to −83; STT word for word) -> `audio/puttu_gemini.wav` (52.1 s; synced 54.5 s). Page `split27.html` from `build/mk_puttu.py` + `build/puttu_ep.js` + `lib/puttu3d.js`.

## Refinements this episode (quality reset)
1. **Real three.js 3D layer** (new `lib/puttu3d.js`, transparent canvas between the SVG wall/counter and an SVG overlay for titles/labels): a steel plate with a layered puttu (cream rice-flour bands with grain bump, bright grated-coconut bands with shred bump), a steel bowl of kadala curry (oil-sheen gravy, 34 chickpeas), a ₹1 coin stack, a split coconut. PBR + environment reflections + soft shadows on the counter.
2. **Anatomy shot**: the puttu lifts apart into its rice and coconut layers while each cost is named.
3. **Money moves**: coins fly off the ₹50 stack into the puttu, the bowl or off-screen (gas) on each cost; the counter above the stack ticks 50 → 24; the last 24 coins glow at the payoff.
4. **Camera**: slow orbit + push-in on the hook, rise during the split, a wide reveal for the coconut, orbit on the callback.

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| Your ₹50 puttu and kadala: the rice in it costs only ₹6. | **84.4 STRONG (chosen)** |
| Your ₹50 puttu kadala: the whole plate costs the hotel just ₹23 to make. | 75.1 |
| Your ₹50 puttu and kadala: the costliest thing on the plate isn't the rice. It's the coconut. | 43.8 (used as the twist) |

## Voice text

```
ഹോട്ടലിൽ, അൻപത് രൂപയുടെ ഒരു പുട്ടും കടലയും. അതിലെ അരിക്ക്, വെറും ആറ് രൂപ! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
ഒരു കുറ്റി പുട്ടിന്, നൂറ് ഗ്രാം അരിപ്പൊടി, ആറ് രൂപ. കടല, അഞ്ച് രൂപ. വെളിച്ചെണ്ണയും ഉള്ളിയും മസാലയും, ആറ് രൂപ. ഗ്യാസ്, രണ്ട് രൂപ. പിന്നെ, പുട്ടിലും കറിയിലും തേങ്ങ, ഏഴ് രൂപ.
ഇനി, ഒരു കൗതുകം. ഈ പ്ലേറ്റിൽ ഏറ്റവും വില, അരിക്കല്ല, തേങ്ങയ്ക്കാണ്. രണ്ട് വർഷം മുൻപ്, കിലോയ്ക്ക് ഇരുപത്തിയെട്ട് രൂപ ആയിരുന്ന തേങ്ങ, ഇപ്പോൾ ഇരട്ടി വിലയ്ക്കാണ്.
എല്ലാം കൂടി, ഏകദേശം ഇരുപത്തിയാറ് രൂപ. ബാക്കി ഇരുപത്തിനാല് രൂപയിൽ നിന്നാണ്, പാചകക്കാരന്റെ കൂലിയും, വാടകയും, കറന്റും. അൻപത് രൂപയുടെ പുട്ടും കടലയും... അരിക്ക്, ആറ് രൂപ. തേങ്ങയ്ക്ക്, ഏഴ്.
```

## Our calculation (example plate: one kutti of puttu + a bowl of kadala curry, ₹50)

| part | ₹ | how |
| --- | --- | --- |
| Rice flour | 6 | ~100 g per kutti × ~₹60/kg (our estimate for puttu podi / ground raw rice) |
| Kadala (black chickpea) | 5 | ~60 g dry × ~₹85-90/kg (chickpea mandi ₹83-111/kg in 2026) |
| Coconut oil, onion, masala | 6 | ~10 ml coconut oil at ~₹400/L (₹4) + onion and spices (~₹2) |
| Gas | 2 | steaming + curry share of a commercial cylinder (our estimate) |
| Coconut | 7 | ~70 g grated (40 g in the puttu, 30 g roasted for the curry); coconut ~₹56-65/kg whole → ~₹0.10 a gram of meat |
| **Total** | **≈ 26** | hotel keeps ≈ ₹24 before the cook's wage, rent and power |

## Facts and sources

- Raw coconut ~₹28/kg a year before mid-2025, ~₹75/kg by mid-2025 (Business Standard) https://www.business-standard.com/india-news/temple-rituals-hit-as-coconut-prices-surge-in-kerala-125070900815_1.html ; all-time high ₹75-80/kg (Onmanorama, Jan 2025) https://www.onmanorama.com/food/features/2025/01/02/coconut-prices-at-all-time-high-kitchen-budget-affected.amp.html
- Kerala coconut ~₹56/kg average (markets ₹54-65) on 3 Dec 2026 (Commodity Online) https://www.commodityonline.com/mandiprices/coconut/kerala
- Coconut oil ₹430 a litre (Business Today, Nov 2025) https://www.businesstoday.in/bt-tv/video/coconut-oil-at-rs430litre-why-keralas-beloved-crop-is-in-crisis-501206-2025-11-07 ; doubled to ₹340 (Onmanorama, Jun 2025) https://www.onmanorama.com/food/features/2025/06/26/coconut-oil-price-surge-reason.html
- Chickpea mandi prices in Kerala, 2026 (Kisan Deals / NaPanta) https://www.kisandeals.com/ml/mandiprices/KABULI-CHANA-CHICKPEAS-WHITE/KERALA/ALL
- Hotel price context: local Kerala breakfast ₹60-150 with tea (Eco Kochi guide) https://www.ecokochi.com/blog/best-kerala-breakfasts-kochi-ranked/ ; puttu-kadala ₹50 on the IRCTC Kerala menu (Logical Indian) https://thelogicalindian.com/railways-food-menu-outrage-19412/

## Accuracy notes

- ₹50 is an example plate price; it varies by hotel and town (screen: "EXAMPLE · APPROX.").
- Quantities per plate and the rice-flour price are our estimates; the 2026 black-chickpea price is approximated from chickpea mandi rates.
- "Two years ago ₹28 → now double": ₹28/kg is the reported price a year before mid-2025 (i.e. 2024); ~₹56/kg is the Dec 2026 Kerala mandi average (exactly 2×). Retail is higher.
- "Coconut ₹7 > rice ₹6" depends on these estimates; the gap is small, so the voice says it plainly and the screen shows both numbers.
