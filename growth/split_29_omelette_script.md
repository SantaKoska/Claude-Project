# Split EP29: ₹20 thattukada omelette (ഒരു രൂപയുടെ കണക്ക്)

Hook (hookscore 84.4 STRONG): "Your ₹20 omelette: everything inside costs only ₹12."
Alternatives: "...the egg inside costs only ₹7." (84.4), "...the egg farmer earns only 85 paise." (80.8; dropped once the Nov 2026 cost figure showed a loss).

## Narration (Gemini TTS Charon, plain style; takes p1, p2, p3, p4; 52.2 s voice, 54.6 s video)
1. തട്ടുകടയിൽ, ഇരുപത് രൂപയുടെ ഒരു ഓംലെറ്റ്. അതിനുള്ളിലെ എല്ലാം കൂടി, വെറും പന്ത്രണ്ട് രൂപ! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
2. മുട്ട, ഏഴ് രൂപ. ഉള്ളിയും മുളകും, രണ്ട് രൂപ. എണ്ണ, രണ്ട് രൂപ. ഗ്യാസ്, ഒരു രൂപ. ആകെ, പന്ത്രണ്ട് രൂപ. കടക്കാരന്, എട്ട് രൂപ ബാക്കി.
3. ഇനി, ഒരു കൗതുകം. കേരളത്തിലെ മുട്ട കൂടുതലും വരുന്നത്, തമിഴ്നാട്ടിലെ നാമക്കലിൽ നിന്നാണ്. അവിടെ, ഒരു മുട്ടയ്ക്ക് കർഷകന് കിട്ടുന്നത്, ആറ് രൂപ. പക്ഷേ, കോഴിത്തീറ്റയിലെ ചോളത്തിന്, വില അമ്പത് ശതമാനം കൂടി. ഒരു മുട്ട ഉണ്ടാക്കാൻ ചെലവ്, ആറ് രൂപ പത്ത് പൈസ.
4. അതായത്, ഓരോ മുട്ടയിലും, കർഷകന്, പത്ത് പൈസ നഷ്ടം. തട്ടുകടക്കാരന്, ഒരു ഓംലെറ്റിൽ, എട്ട് രൂപ. അതിൽ നിന്നാണ് കൂലിയും വാടകയും. ഇരുപത് രൂപയുടെ ഓംലെറ്റ്... മുട്ട ഉണ്ടാക്കിയ കർഷകന്, ഒന്നുമില്ല.

## Model (our own calculation, EXAMPLE · APPROX.)
- Omelette ₹20 (single-egg thattukada omelette; our assumption, ₹20-25 is common).
- Egg bought by the shop ≈ ₹7 (Namakkal farm-gate ₹6.00 + transport/trader margin; our estimate. Kerala retail was ₹8.50-9 in July 2026 when farm-gate was ~₹6.50, Onmanorama).
- Onion + green chilli + curry leaf ≈ ₹2, oil ≈ ₹2, gas ≈ ₹1 (our estimates). Total ≈ ₹12; shop keeps ≈ ₹8 before wages, rent, power.
- Twist: Namakkal NECC rate ₹6.00/egg on 28 Dec 2026 (poultry.care NECC table; ₹6.05 on 18-19 Dec). Production cost "around Rs 6.10" per a NECC Namakkal zone official (Nov 2026 report). Maize up from ~₹22 to ₹33-34/kg (+50-55%, Nov 2026 report).
- Namakkal = Kerala's main egg supplier (Onmanorama Jul 2026; traders).

## Accuracy notes
- "-10 paise" is the NECC rate vs the quoted average cost on these dates; it changes daily and some farms do better or worse. Farmers were also reported selling below the NECC rate (so the real margin may be worse).
- "Farmer gets nothing" is the rounded callback of ₹6.00 - ₹6.10; on screen "≈ ₹0".
- Aggregator egg-rate sites disagree on some days; we used the 28 Dec value and the 18-19 Dec value as a check.

## Sources
- poultry.care NECC egg market table (28 Dec 2026, Namakkal 600 per 100); todayeggrateindia Namakkal (19 Dec 2026 ₹6.05).
- DT Next / IANS: "Maize prices surge raises egg production costs in TN's Namakkal" (Nov 2026): cost ~₹6.10, maize ₹22 → ₹33-34/kg.
- SME Times / IANS (31 Aug 2026): cost ~₹5.50 vs farm-gate ₹5.20.
- Onmanorama, Kerala egg price hike (3 Jul 2026): retail ₹8.50-9, Namakkal main supplier.

## Build
- lib/omelette3d.js (from kappa3d.js): steel plate, displaced omelette sheet with fried patches, onion/chilli/curry-leaf bits; in the split a whole egg, a red-onion half and a green chilli rise out; coconut-oil bowl; 20 ₹1 coins. Twist: a 30-egg pulp tray, then two maize cobs.
- build/omlt_ep.js, build/mk_omlt.py, split29.html.
