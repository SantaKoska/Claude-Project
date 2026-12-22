# Split EP23 "ഒരു രൂപയുടെ കണക്ക്": the egg puff (₹25), and why only half an egg

Owner asked for the next video (22 Dec 2026). Topic check: egg puffs not done before. Cheap daily Kerala bakery buy (the winning mould).
Voice: Gemini TTS, Charon, plain, four short takes (pitch 151 / 123 / 127 / 131 Hz; take 3 retried twice: 103 and 173 Hz before 127; take 1 kept at 151 Hz, bright but not deep; floors −58 to −77 dB; STT word for word) -> `audio/puffs_gemini.wav` (42.2 s; synced 44.4 s). Page `split23.html` from `build/mk_puffs.py` + `build/puffs_ep.js`. 7 TTS requests used.
No drawn food: a bakery price card and a plain egg shell that splits in half. A real egg-puff photo from the owner can go in `assets/split23/`.

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| An egg puff costs ₹25. The egg inside? Just ₹4, because it's only half an egg. | **59.5 (chosen: the Kerala half-egg argument)** |
| ₹25 egg puff: the pastry costs more than the egg. ₹6 vs ₹4. | 64.9 (used as the first split line) |
| Why is there only half an egg in your ₹25 egg puff? A full egg would cut the bakery's share by 40%. | 48.0 (used as the twist) |

## Voice text

```
ഒരു മുട്ട പഫ്സ്, ഇരുപത്തിയഞ്ച് രൂപ. അതിലെ മുട്ടയ്ക്ക്, വെറും നാല് രൂപ! കാരണം, മുട്ട പകുതിയേ ഉള്ളൂ. ഓൺലൈനിലെ വിലകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
മുട്ടയേക്കാൾ ചെലവ്, പുറത്തെ പേസ്ട്രിക്കാണ്. മൈദയും വനസ്പതിയും കൂടി, ആറ് രൂപ. ഉള്ളിയും മസാലയും, രണ്ട്. ഓവനും ഗ്യാസും, ഒന്ന്. ബേക്കറുടെ ശമ്പളം, ഒരു പഫ്സിന് രണ്ട് രൂപ.
ചെലവ് ആകെ, ഏകദേശം പതിനഞ്ച്. ബാക്കി, പത്ത് രൂപ, ബേക്കറിക്ക്. വാടകയും കറന്റും, ഇതിൽ നിന്നാണ്.
ഇനി, ഒരു കൗതുകം. മുട്ട മുഴുവൻ വെച്ചാലോ? ചെലവ് നാല് രൂപ കൂടും. ബേക്കറിക്ക് കിട്ടുന്നത്, പത്തിൽ നിന്ന് ആറായി കുറയും. ഇരുപത്തിയഞ്ച് രൂപയുടെ പഫ്സ്... മുട്ടയ്ക്ക്, നാല്.
```

## Our calculation (example ₹25 egg puff, a bakery making ~500 a day)

| part | ₹ | how |
| --- | --- | --- |
| Half egg | 4 | egg ₹8-8.50 retail in Kerala (2026) ÷ 2 |
| Pastry (maida + vanaspati) | 6 | ~45 g maida × ₹54/kg ≈ ₹2.4 + ~25 g vanaspati × ₹147/kg (15 kg tin ₹2,205) ≈ ₹3.7 |
| Onion masala | 2 | onion, oil, spices; our estimate |
| Oven + gas | 1 | our estimate |
| Baker's wage | 2 | ~₹25,000 a month ÷ 26 days ÷ 500 puffs ≈ ₹1.9 (our estimate, in line with Kerala bakery/kitchen job ads) |
| **Costs** | **15** | |
| **Bakery keeps** | **10** | before rent and power (said in the voice); not profit |

Twist: a whole egg adds ≈ ₹4, so the bakery's ₹10 falls to ≈ ₹6 (40% less).

## Facts and sources

- Egg puff ₹25 (Swiggy listing, Tharavadu Bakery, Kothamangalam) https://www.swiggy.com/city/kottayam/tharavadu-bakery-kothamangalam-rest1259749
- Why only half an egg: it keeps the pocket shape, and bulk bakeries use it to save cost (Kerala Kaumudi) https://keralakaumudi.com/en/news/lifestyle/general/why-only-half-an-egg-in-egg-puffs-know-answer-to-the-long-lasting-question-1531803
- White egg ₹8.50-9 retail in many Kerala markets (Onmanorama, 3 Jul 2026) https://www.onmanorama.com/food/features/2026/07/03/kerala-egg-price-hike.html ; one egg Rs 8 (Kerala Kaumudi) https://keralakaumudi.com/en/news/kerala/general/important-update-for-street-food-lovers-in-kerala-this-change-could-be-introduced-soon-1654145
- Maida ≈ ₹53.75/kg, Kerala average (KisanDeals) https://www.kisandeals.com/ml/mandiprices/MAIDA-ATTA/KERALA/ALL
- Vanaspati 15 kg tin ₹2,205 (Hyperpure listing) https://www.hyperpure.com/in/ruchi-no-1-vanaspati-15-kg-tin
- Bakery costs rising with sugar, egg, coconut oil and fat prices (Kerala Kaumudi, Palakkad, Aug 2026) https://keralakaumudi.com/kerala/special/bakery-1791848

## Accuracy notes

- Portions (45 g maida, 25 g fat), masala, oven and wage per puff are our estimates; the screen says "EXAMPLE · APPROX. · OUR CALCULATION". The brand of fat is not named (vanaspati).
- Puff prices vary (₹20-30); ₹25 is one listed price, said as the example.
- "Bakery keeps ₹10" is before rent and power, never called profit. We do not say why a bakery uses half an egg beyond what the source says.
