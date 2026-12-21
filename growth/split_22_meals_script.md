# Split EP22 "ഒരു രൂപയുടെ കണക്ക്": the Kerala hotel meals (ഊണ്), where ₹100 goes

Owner picked it on 21 Dec 2026 after the reach check (back to cheap daily Kerala buys). Topic check: not done before.
Voice: Gemini TTS, Charon, plain, three short takes (pitch 125 / 123 / 118 Hz; take 3 was 176 Hz on the first try and was regenerated, then denoised with afftdn + gate from a −55 dB floor; STT word for word) -> `audio/meals_gemini.wav` (52.4 s; synced 54.8 s). Page `split22.html` from `build/mk_meals.py` + `build/meals_ep.js`.
No drawn food (owner rule): a chalk menu board "ഊണ് ₹100", an empty banana leaf with steel bowls and a tumbler, a commercial gas cylinder, a shuttered hotel. A real meals photo from the owner can go in `assets/split22/`.

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| A Kerala hotel meals costs ₹100. The unlimited rice on your plate? Just ₹12 to the hotel. | **58.0 (chosen)** |
| In a ₹100 hotel meals, the curries cost the hotel almost double the rice: ₹22 vs ₹12. | 57.4 (used in the split) |
| ₹100 hotel meals: the hotel keeps ₹44. Rent and power come out of that. | 46.5 |

## Voice text

```
ഒരു ഹോട്ടൽ ഊണ്, നൂറ് രൂപ. ചോറ് എത്ര വേണമെങ്കിലും. പക്ഷേ, ആ ചോറിന് ഹോട്ടലിന് ചെലവ്, വെറും പന്ത്രണ്ട് രൂപ! ഓൺലൈനിലെ വിലകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
സാമ്പാറും പരിപ്പും തോരനും മോരും അച്ചാറും പപ്പടവും, എല്ലാ കറികളും കൂടി, ഏകദേശം ഇരുപത്തിരണ്ട് രൂപ. ചോറിനേക്കാൾ കൂടുതൽ. പിന്നെ, ഗ്യാസ്, ഒൻപത് രൂപ. പാചകക്കാരനും സഹായികൾക്കും ശമ്പളം, ഒരു ഊണിന് പതിമൂന്ന് രൂപ.
ഇനി, ഒരു കൗതുകം. ഈ വർഷം മെയിൽ, ഒരു കൊമേഴ്സ്യൽ ഗ്യാസ് സിലിണ്ടറിന് മൂവായിരം രൂപ കടന്നു. അന്ന്, കേരളത്തിലെ ഹോട്ടലുകൾ ഒരു ദിവസം അടച്ചിട്ടു. ചെലവ് ആകെ, ഏകദേശം അൻപത്തിയാറ്. ബാക്കി, നാൽപ്പത്തിനാല് രൂപ, ഹോട്ടലിന്. വാടകയും കറന്റും വെള്ളവും, ഇതിൽ നിന്നാണ്. നൂറ് രൂപയുടെ ഊണ്... ചോറിന്, പന്ത്രണ്ട്.
```

## Our calculation (example: a ₹100 veg meals, a small Kerala hotel serving ~200 meals a day)

| part | ₹ | how |
| --- | --- | --- |
| Rice | 12 | 200 g raw matta a plate, refills included (our estimate) × ₹60/kg (open-market matta ₹60+, Matta Vadi retail ₹63-65, Nov-Dec 2026) |
| Curries (sambar, parippu, thoran, moru, pickle, pappadam) | 22 | our estimate: dal ~₹4, vegetables ~₹9, coconut ~₹5, oil, spices, pickle, pappadam ~₹4 |
| Gas | 9 | commercial 19 kg ≈ ₹2,860 (₹2,840 Kochi 1 Nov + ₹20 Dec) ≈ ₹150/kg × ~60 g a meal (our estimate) |
| Staff | 13 | cook ₹35,000 + two helpers ₹17,000 = ₹69,000 a month ÷ 26 days ÷ 200 meals ≈ ₹13 |
| **Costs** | **56** | |
| **Hotel keeps** | **44** | before rent, power, water, waste (said in the voice); not profit |

GST left out: many small hotels are under the registration threshold; prices vary ₹80-140.

## Facts and sources

- Lunch/meals ₹80-140 in Kochi, May 2026, owners blaming LPG (Kerala Kaumudi, "Rs 140 for meals, Rs 18 for tea…") https://keralakaumudi.com/en/news/rs-140-for-meals-rs-18-for-tea-food-prices-soar-in-restaurants-as-lpg-price-rises-1740330
- May 2026: one-time ₹993 hike on the 19 kg commercial cylinder; price crossed ₹3,000; KHRA shut hotels and restaurants across Kerala on 6 May (Onmanorama, 1 and 6 May 2026) https://www.onmanorama.com/news/kerala/2026/05/01/lpg-price-hike-hotels-restaurants-to-shut-across-kerala-on-may-6.html ; (Kerala Kaumudi) https://keralakaumudi.com/en/news/lpg-price-hike-commercial-cylinder-crosses-rs-3000-restaurants-in-crisis-1740922 ; (Khaleej Times) https://www.khaleejtimes.com/world/asia/restaurants-in-kerala-to-shut-on-may-6-operators-protest-steep-hike-in-lpg-prices
- Commercial LPG ₹2,828 in Kochi (1 Oct 2026, Onmanorama) https://www.onmanorama.com/news/business/2026/10/01/lpg-price-hiked-keralam-rates-october-1-aks.html ; ₹2,840 (1 Nov, Manorama) and +₹20 in December (see split_11 sources)
- Matta rice: Supplyco ₹33/kg; open market several varieties above ₹60/kg (Kerala Kaumudi, 13 Dec 2026) https://www.keralakaumudi.com/en/KERALA/GENERAL/budget-friendly-government-markets-a-major-hit-1793577 ; Matta Vadi retail ₹63-65 (Nov 2026) https://www.keralakaumudi.com/en/kerala/general/rising-prices-hit-household-budgets-1826476
- Cook wages ₹35,000-47,000 (Kerala job listings) https://www.evaniosjobs.com/job-details/2458283/south-indian-cook-job-in-kochi ; https://www.evaniosjobs.com/job-apply/2498226/south-indian-cook-job-in-pala
- Kitchen helper ₹14,000-20,000 https://www.evaniosjobs.com/job-apply/2424080/kitchen-helper-job-in-kochi ; https://www.evaniosjobs.com/job-apply/2534100/kitchen-helper-job-in-chathannoor

## Accuracy notes

- Portion sizes, curry costs, gas per meal and 200 meals a day are our estimates; the screen says "EXAMPLE · APPROX. · OUR CALCULATION".
- "Hotel keeps ₹44" is before rent, power, water and waste, never called profit.
- The May shutdown was one day (6 May); the cylinder figure is "crossed ₹3,000" as reported.
