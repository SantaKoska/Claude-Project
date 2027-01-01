# അകത്ത് EP5: how does an auto fare meter count your money? (script, 1 Jan 2027; waiting for the owner's yes)

Why: EP31 (auto fare) 17,995 views at 22 h and EP2 (three wheels) 4,299 at 3.6 h on 1 Jan 2027: the auto topic is what viewers want now, and the ₹40 fare recommendation is still in the news.
Hook (75.1 STRONG): "Your ₹30 auto fare doesn't buy kilometres. It buys 1,200 turns of a wheel."
Title: ഓട്ടോ മീറ്റർ ₹30 കണക്കാക്കുന്നത് എങ്ങനെ? | Auto Meter Explained

## Voice (one take, gemini-3.8-flash-tts, Charon, no style prompt; about 60 s)
```
മുപ്പത് രൂപയുടെ ഓട്ടത്തിന്, നിങ്ങൾ കാശ് കൊടുക്കുന്നത് കിലോമീറ്ററിനല്ല. ചക്രത്തിന്റെ, ആയിരത്തി ഇരുന്നൂറോളം കറക്കത്തിനാണ്!

അപ്പോൾ, ടയർ തേഞ്ഞാലോ? നിങ്ങളുടെ ചാർജ് കൂടുമോ?

ഓട്ടോ മീറ്ററിന്, റോഡ് കാണാൻ പറ്റില്ല. ദൂരവും അറിയില്ല. അതിന് അറിയാവുന്നത്, ഒന്ന് മാത്രം. എണ്ണാൻ!

ചക്രം കറങ്ങുമ്പോൾ, ഒരു സെൻസർ, മീറ്ററിലേക്ക് സിഗ്നൽ അയയ്ക്കും. ഒരു കിലോമീറ്ററിന് എത്ര സിഗ്നൽ എന്ന്, മീറ്ററിനുള്ളിൽ നേരത്തേ സെറ്റ് ചെയ്തിട്ടുണ്ട്.

ഒന്നര കിലോമീറ്റർ കഴിഞ്ഞാൽ, ഓരോ രൂപ കൂടാനും, അമ്പതോളം കറക്കം.

ബ്ലോക്കിൽ കിടന്നാലോ? ചക്രം നിന്നു. അപ്പോൾ മീറ്റർ, സമയം എണ്ണിത്തുടങ്ങും.

ഈ കണക്ക്, ആരെങ്കിലും മാറ്റിയാലോ? അതിനാണ്, ഈ സീൽ. സർക്കാർ പരിശോധിച്ച്, പൂട്ടിയത്. മിനിമം ചാർജ് നാൽപ്പത് ആയാൽ, മീറ്ററിലെ കണക്കും മാറ്റണം.

ടാക്സി എന്ന പേര് വന്നത് പോലും, ഈ പെട്ടിയിൽ നിന്നാണ്. ടാക്സിമീറ്റർ!

ഇനി, ആ തേഞ്ഞ ടയർ. തേഞ്ഞാൽ, ചക്രം ചെറുതാകും. ഒരേ ദൂരത്തിന്, കൂടുതൽ കറങ്ങണം. അതെ, ചാർജ് കൂടും! പക്ഷേ, പത്ത് കിലോമീറ്റർ ഓടിയാൽ... ഏകദേശം നാല് രൂപ മാത്രം.

നിങ്ങളുടെ നാട്ടിലെ ഓട്ടോ, മീറ്റർ ഇടാറുണ്ടോ?
```

## Numbers (our calculation, APPROX. on screen)
- Tyre 4.00-8, outside diameter about 400 mm (listings: 390, 400, 420 mm): 1.257 m a turn, about 796 turns a km, 1,194 turns in 1.5 km (range 1,137-1,224).
- ₹15 a km after 1.5 km: 1 rupee = 66.7 m = about 53 turns.
- Worn tyre: 5 mm of tread gone (8 mm new, TradeIndia listing) = 390 mm, 2.6% more turns. 10 km: ₹157.50 becomes ₹161.35, so about ₹4.

## Sources
- Tyre wear changes the meter's constant: EU taximeter directive 77/95/EEC (legislation.gov.uk/eudr/1977/95).
- Pulses from a wheel or transmission sensor, set pulses per km: en.wikipedia.org/wiki/Taximeter; parkingday.org/how-an-auto-rickshaw-meter-works; Sansui 786 catalogue (example constant 700 pulses/km).
- Meter constant K and testing in India: Legal Metrology (General) Rules 2011, Eighth Schedule Part VIII. Kerala department re-verifies and stamps taxi meters: indiankanoon.org/doc/102987491.
- Meter must be verified again after a fare change: supertaximeter.com/blog/auto-rickshaw-meter-fare-india (general guide); Bengaluru 2025 did this (Deccan Herald).
- "Taxi" is short for taximeter cab: merriam-webster.com/wordplay/taxicab-etymology-origin-word-history.
- ₹40 is a recommendation; no approval found on 1 Jan 2027. The voice says "if". Recheck before posting.

## Not claimed
No meter fraud by drivers, no penalty, no Kerala re-sealing fee or deadline (not found). Signals per km differ between meters, so no number in the voice.

## Shots (reuses the auto31.py world)
1 wheel spinning in close-up with a turn counter racing to 1,200 and a ₹30 meter beside it. 2 new and worn tyre side by side, "?". 3 the meter on the dashboard, then its front lifts off: display, circuit board, sensor wire, seal. 4 a see-through auto: a light pulse runs from the wheel to the meter on every turn. 5 meter ticks ₹30 to ₹31 as the wheel turns 53 times. 6 traffic block: wheel still, a clock takes over. 7 macro of the seal wire and lead. 8 "TAXI" roof sign, letters extend into TAXIMETER. 9 new and worn tyre race the same road, the worn one's counter runs ahead, +₹4. 10 meter flag goes down, closing question.
