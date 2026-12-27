# Split EP28: ₹40 plate of kappa (ഒരു രൂപയുടെ കണക്ക്)

Hook (hookscore 84.4 STRONG): "Your ₹40 plate of kappa: the kappa in it costs only ₹10."
Alternatives: "...the farmer who grew it gets just ₹4." (52.0), "A kilo of kappa costs ₹40 to grow. The government buys it for ₹12." (54.9)

## Narration (Gemini TTS Charon, plain style; takes p1b, p2, p3b, p4b denoised; 44.0 s voice, 46.3 s video)
1. ഹോട്ടലിൽ, നാൽപ്പത് രൂപയുടെ ഒരു പ്ലേറ്റ് കപ്പ. അതിലെ കപ്പയ്ക്ക്, വെറും പത്ത് രൂപ! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
2. ഒരു പ്ലേറ്റിന്, മുന്നൂറ് ഗ്രാം പച്ചക്കപ്പ, പത്ത് രൂപ. തേങ്ങ, നാല് രൂപ. വെളിച്ചെണ്ണയും ഉള്ളിയും മുളകും, നാല് രൂപ. ഗ്യാസ്, രണ്ട് രൂപ. എല്ലാം കൂടി, ഇരുപത് രൂപ.
3. ഇനി, ഒരു കൗതുകം. ഒരു കിലോ കപ്പ വിളയിക്കാൻ, കർഷകന് ചെലവ്, നാൽപ്പത് രൂപ. പക്ഷേ, സർക്കാരിന്റെ താങ്ങുവില, കിലോയ്ക്ക്, വെറും പന്ത്രണ്ട് രൂപ.
4. അതായത്, ഈ പ്ലേറ്റിലെ കപ്പയ്ക്ക്, താങ്ങുവിലയിൽ കർഷകന് കിട്ടുന്നത്, നാല് രൂപ മാത്രം. ഹോട്ടലിന്റെ കയ്യിൽ ബാക്കി, ഏകദേശം ഇരുപത് രൂപ. അതിൽ നിന്നാണ് കൂലിയും വാടകയും. നാൽപ്പത് രൂപയുടെ കപ്പ... കർഷകന്, നാല് രൂപ.

## Model (our own calculation, EXAMPLE · APPROX.)
- Plate: ₹40 (typical Kerala hotel/thattukada boiled kappa plate; our assumption, ₹30-50 range).
- Raw kappa ~300 g per plate at ~₹35/kg retail ≈ ₹10. Mandi: Kanjirappally avg ₹38/kg, range ₹3,500-4,000/quintal (NaPanta / KisanDeals aggregator listings, mid-2026).
- Coconut (grated, ~1/6 nut at the Dec 2026 high, ~₹56/kg mandi, see EP27) ≈ ₹4; coconut oil (~₹278/kg wholesale, Commodity Online 24 Dec 2026), shallot, chilli ≈ ₹4; gas ≈ ₹2. Total ≈ ₹20.
- Twist: Kerala Kaumudi report (19 Dec 2026, read via search summary; the site is not fetchable here): the state's direct purchase/support price for tapioca is still ₹12/kg while farmers say growing it costs ~₹40/kg, and the demand to raise it is not being considered.
- Payoff: 300 g × ₹12/kg = ₹3.6 ≈ ₹4 at the support price. Hotel keeps ≈ ₹20 before wages, rent, power.

## Accuracy notes
- The ₹4 is "at the support price", not what every farmer gets: open-market mandi rates vary widely (₹8-40/kg in 2026). The voice says "താങ്ങുവിലയിൽ" (at the support price).
- ₹40/kg production cost is the farmers' figure as reported, not our own.
- No brand, no hotel named.

## Sources
- Kerala Kaumudi, "Price revision not implemented, support price not supporting farmers" (19 Dec 2026): keralakaumudi.com/en/kerala/general/price-revision-not-implemented-support-price-not-supporting-farmers-1658063
- NaPanta tapioca, Kanjirappally / Kuttoor / Pampady listings; KisanDeals Kanjirappally market (2026).
- Commodity Online coconut oil Kerala wholesale, 24 Dec 2026; coconut mandi (EP27 sources).

## Build
- lib/kappa3d.js (from puttu3d.js): steel plate with 30 smooth waxy boiled-kappa chunks + coconut flakes, curry leaves, green chilli rings; kanthari chammanthi bowl; 40 ₹1 coins; twist = three raw tapioca roots with bark texture, one cut showing white flesh.
- build/kappa_ep.js, build/mk_kappa.py, split28.html. The payoff phrases were re-timed by hand from silences (sync gave the "₹20" sentence only 1 s).
