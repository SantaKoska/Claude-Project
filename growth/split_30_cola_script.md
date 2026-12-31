# Split EP30: ₹20 cold drink (ഒരു രൂപയുടെ കണക്ക്)

Hook (hookscore 84.4 STRONG): "Your ₹20 cold drink: the sugar inside costs only ₹1."
Alternatives: "...₹5.70 of it is tax." (54.8), "Your ₹20 cold drink is taxed like a cigarette." (51.8; dropped: cigarettes' move to 40% is not clearly in force).

## Narration (Gemini TTS Charon, plain style; takes p1-p4; 54.6 s)
1. കടയിലെ, ഇരുപത് രൂപയുടെ ഒരു കുപ്പി കോൾഡ് ഡ്രിങ്ക്. അതിലെ പഞ്ചസാരയ്ക്ക്, വെറും ഒരു രൂപ! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
2. ഒരു കുപ്പിയിൽ, ഏകദേശം ഇരുപത്തിയഞ്ച് ഗ്രാം പഞ്ചസാര. അതായത്, ആറ് പഞ്ചസാരക്കട്ട. വില, ഒരു രൂപ. കടക്കാരന്, മൂന്ന് രൂപ. വിതരണവും വണ്ടിക്കൂലിയും, മൂന്ന് രൂപ. കുപ്പിയും ഗ്യാസും കമ്പനിയും, ഏകദേശം ഏഴ് രൂപ. ആകെ, പതിനാല് രൂപ. അപ്പോൾ, ബാക്കി ആറ് രൂപ എവിടെ?
3. ഇനി, ഒരു കൗതുകം. ആ ആറ് രൂപ, നികുതിയാണ്. കോൾഡ് ഡ്രിങ്കിന്റെ ജി.എസ്.ടി, നാൽപ്പത് ശതമാനം. ആഡംബര കാറിനും, സ്വകാര്യ വിമാനത്തിനും ഉള്ള, അതേ നിരക്ക്!
4. അതായത്, ഇരുപത് രൂപയുടെ കുപ്പിയിൽ, സർക്കാരിന്, ആറ് രൂപ. പഞ്ചസാരയ്ക്ക്, ഒരു രൂപ. ഉള്ളിലെ മധുരത്തിന്റെ, ആറിരട്ടി നികുതി! ഇരുപത് രൂപയുടെ കോൾഡ് ഡ്രിങ്ക്... പഞ്ചസാര, ഒരു രൂപ.

## Model (our own calculation, EXAMPLE · APPROX.; generic 250 ml sweetened aerated drink, no brand)
- GST 40% included in MRP: 20 × 40/140 = ₹5.71 ≈ ₹6 (aerated, sweetened beverages moved to the 40% slab under GST 2.0, effective 22 Sep 2025; the slab also covers luxury cars, yachts and private aircraft).
- Sugar: a typical sweetened cola label shows ~10-11 g per 100 ml → ~25 g in 250 ml ≈ 6 cubes of ~4 g. At ~₹40-50/kg sugar ≈ ₹1.
- Shop ≈ ₹3 (≈15% trade margin; older trade data puts retailer margin ~15%, Open Magazine estimates up to 30% on a ₹100 can).
- Distribution + transport ≈ ₹3 (distributor 14-18% in older trade data; Open Magazine: ₹12-15 distributor + ₹1.5-2 freight + ₹1-1.5 warehousing per ₹100 can).
- Bottle, CO2, concentrate, plant, ads, brand ≈ ₹7 (the remainder). Total without tax ≈ ₹14.
- Payoff: tax ₹6 ≈ 6× the sugar cost.

## Accuracy notes
- Margins are estimates scaled from a ₹100-can article and older trade data; the tax figure is exact arithmetic.
- No brand, logo or real label: on-screen bottle reads "COLD DRINK 250 ml".
- Plain soda / sparkling water without sugar is in the 5% slab, not 40%; we only talk about sweetened cold drinks.

## Sources
- Down To Earth: "New tax regime under GST discourages aerated beverage consumption" (40% = 28 + 12).
- ClearTax: GST on cold drinks; 40% GST items list (luxury cars, yachts, private aircraft, aerated drinks).
- Business Today (5 Sep 2025): GST reform 2025, 40% tax on cold drinks.
- Open Magazine: "That ₹100 can of soda? You're mostly paying taxes and middlemen" (read via search summary; site not fetchable here).

## Build
- lib/cola3d.js (from omelette3d.js): clear PET bottle (lathe, physical material, clearcoat), dark cola liquid with rising bubbles, white cap, generic navy/lime label, six sugar cubes, 20 ₹1 coins. Explode: cap lifts, label slides up, liquid rises; 6 coins fly off on "നികുതി".
- build/cola_ep.js, build/mk_cola.py, split30.html.
