# Split EP25 "ഒരു രൂപയുടെ കണക്ക്" (Christmas 2): the ₹4,000 Bengaluru-Kochi Christmas bus ticket

Owner asked for "another video Christmas related" on 25 Dec 2026 (after EP24 Bevco). Picked the Christmas homecoming bus fare: a daily Kerala pain point (Malayalis in Bengaluru), in the news this month, and it fits the split mould (a price everyone knows, what it really costs, who keeps the rest). Generic sleeper coach, no operator or app named, no CTA, no advice.
Voice: Gemini TTS, Charon, plain, four takes (pitch 151 / 115 / 115 / 126 Hz; take 3 redone twice, the first was 167 Hz; floors −64 to −80 dB; STT word for word) -> `audio/xbus_gemini.wav` (63.1 s; synced 65.2 s). Page `split25.html` from `build/mk_xbus.py` + `build/xbus_ep.js`.

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| Your ₹4,000 Christmas bus ticket: it costs the bus just ₹950 to carry you. | **75.1 STRONG (chosen)** |
| One Christmas night bus trip to Kerala earns the owner as much as 9 normal trips. | 36.7 |
| Bengaluru to Kochi by bus at Christmas: ₹4,000. On a normal day: ₹1,400. Same bus, same road. | 35.4 |

## Voice text

```
ക്രിസ്മസിന് ബെംഗളൂരുവിൽ നിന്ന് കൊച്ചിയിലേക്ക്, നാലായിരം രൂപയുടെ ഒരു സ്ലീപ്പർ ബസ് ടിക്കറ്റ്. നിങ്ങളെ കൊണ്ടുപോകാൻ ബസിന് ചെലവ്, വെറും തൊള്ളായിരത്തി അൻപത് രൂപ! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
ഒരു ട്രിപ്പിൽ ഡീസൽ, ഏകദേശം പത്തൊമ്പതിനായിരം രൂപ. ടോൾ, മൂവായിരം. ഡ്രൈവർമാർക്കും ക്ലീനർക്കും, മൂവായിരം. പെർമിറ്റും നികുതിയും, മൂവായിരം. മുപ്പത് സീറ്റിൽ വീതിച്ചാൽ, ഒരു സീറ്റിന്, ഏകദേശം തൊള്ളായിരത്തി അൻപത് രൂപ.
ഇനി, ഒരു കൗതുകം. സാധാരണ ദിവസം ഇതേ ടിക്കറ്റിന്, ആയിരത്തി നാനൂറ് രൂപ മാത്രം. ചെലവ് രണ്ട് ദിവസവും ഒന്നുതന്നെ. ആപ്പിന്റെ കമ്മീഷൻ കഴിഞ്ഞ്, ഉടമയ്ക്ക് ഒരു സീറ്റിന്, സാധാരണ ദിവസം മുന്നൂറ്റി പത്ത്. ക്രിസ്മസിന്, രണ്ടായിരത്തി അറുനൂറ്റി അൻപത്!
ഒരു ക്രിസ്മസ് ട്രിപ്പിൽ, ഏകദേശം എൺപതിനായിരം രൂപ. സാധാരണ ഒമ്പത് ട്രിപ്പിന്റേത്, ഒരൊറ്റ രാത്രിയിൽ. ബസിന്റെ ലോണും അറ്റകുറ്റപ്പണിയും, ഇതിൽ നിന്നാണ്. നാലായിരം രൂപയുടെ ടിക്കറ്റ്... ബസിന് ചെലവ്, തൊള്ളായിരത്തി അൻപത്.
```

## Our calculation (example: one A/C sleeper, Bengaluru -> Kochi, ~560 km, 30 berths, full)

| part | ₹ per trip | how |
| --- | --- | --- |
| Diesel | ≈ 19,000 | 560 km ÷ ~3 km/L (heavy A/C multi-axle; KSRTC averages just under 4, a private stage bus 3.5) ≈ 187 L × ~₹100/L (Karnataka and Kerala prices mixed) |
| Tolls | ≈ 3,000 | multi-axle rates at the plazas on the route (our estimate) |
| Two drivers + cleaner | ≈ 3,000 | trip wages and bata (our estimate) |
| Permit and tax share | ≈ 3,000 | inter-state contract-carriage tax spread per trip (our estimate) |
| Misc. (insurance, cleaning) | ≈ 500 | |
| **Total** | **≈ 28,500** | ÷ 30 berths = **≈ ₹950 a seat** |

| per seat | normal day | Christmas |
| --- | --- | --- |
| Fare | 1,400 | 4,000 |
| Booking app (assumed 10%) | 140 | 400 |
| Running cost | 950 | 950 |
| **Owner keeps** | **310** | **2,650** |
| × 30 berths | ≈ 9,300 | ≈ 79,500 ("about ₹80,000") |

Ratio 79,500 ÷ 9,300 ≈ 8.5, said as "about nine" (on screen "≈ 9").

## Facts and sources

- Bengaluru-Kochi sleeper fares at Christmas ₹3,300-4,100 vs a normal ₹1,300-1,500; flights ₹13,550-17,700 (Kerala Kaumudi, 11 Dec 2026) https://www.keralakaumudi.com/en/kerala/general/flight-and-bus-ticket-prices-to-kerala-soar-1835549
- No train tickets, soaring bus fares for Malayalis going home for Christmas (Onmanorama, 17 Dec 2026) https://www.onmanorama.com/news/kerala/2026/12/17/no-train-tickets-soaring-bus-fares-malayalis-struggle-to-get-home-for-christmas.html
- Bus mileage: private stage buses ~3.5 km/L (operators, Kerala Kaumudi) https://keralakaumudi.com/en/kerala/general/kerala-private-bus-crisis-expert-committee-1777937 ; KSRTC just under 4 km/L https://keralakaumudi.com/en/kerala/general/different-driving-styles-different-mileage-readings-ksrtcs-new-training-penalty-for-drivers-1650866
- Diesel ₹104.15/L in Kerala (BankBazaar, 13 Nov 2026) https://www.bankbazaar.com/fuel/diesel-price-kochi.html

## Accuracy notes

- Toll, crew, permit and app commission are our estimates, not published figures: the screen says "EXAMPLE · APPROX. · OUR CALCULATION", the voice says "ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്ക്".
- A full bus is assumed both ways; the return trip from Kochi around 24-25 Dec often runs near-empty, which eats into the Christmas margin (the voice's "loan and maintenance come out of this" line points at fixed costs, not at profit).
- ₹950 is the running cost per seat per trip; it excludes the bus loan, depreciation, insurance premiums beyond the trip share and idle days.
- No operator, no app, no claim of illegality, no advice.
