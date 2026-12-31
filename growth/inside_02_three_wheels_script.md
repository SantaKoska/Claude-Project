# അകത്ത് EP2: why does an auto have three wheels? (script, 31 Dec 2026)

Hook (75.7 STRONG): "Your auto has no steering wheel. Why? It was never built to carry you."
Title: ഓട്ടോയ്ക്ക് എന്തുകൊണ്ട് 3 ചക്രം?

## Voice (one take, gemini-3.8-flash-tts, Charon, no style prompt; about 65-75 s)
```
ഓട്ടോയ്ക്ക്, സ്റ്റിയറിങ് വീൽ ഇല്ല. എന്തുകൊണ്ട്? കാരണം, ഇത് ആദ്യം ഉണ്ടാക്കിയത്, നിങ്ങളെ കയറ്റാനേ അല്ല!

പിന്നെ എന്തിന്? എന്തുകൊണ്ട്, മൂന്ന് ചക്രം മാത്രം?

ആദ്യം, അതിന്റെ മിടുക്ക് നോക്കാം. മുന്നിൽ, ഒറ്റ ചക്രം. അതുകൊണ്ട് തിരിയാൻ, മൂന്ന് മീറ്റർ റേഡിയസ് പോലും വേണ്ട. ഒരു പഴയ ആൾട്ടോ കാറിന്, നാലര മീറ്ററിലധികം വേണം.

നിരപ്പില്ലാത്ത നിലത്ത്, നാല് കാലുള്ള സ്റ്റൂൾ ആടും. മൂന്ന് കാലുള്ളത്, ആടില്ല. പക്ഷേ, വേഗത്തിൽ വളച്ചാൽ... മറിയാനും എളുപ്പമാണ്.

എന്നാൽ, കഥ തുടങ്ങുന്നത് ഇവിടെയല്ല. ആയിരത്തി തൊള്ളായിരത്തി നാൽപ്പത്തിയെട്ട്. ഇറ്റലി. ഒരു വിമാന എഞ്ചിനീയർ, വെസ്പ സ്കൂട്ടറിന്റെ മുൻഭാഗം എടുത്തു. പിന്നിൽ, രണ്ട് ചക്രവും, സാധനം കയറ്റാൻ ഒരു തട്ടും വെച്ചു.

മുന്നിൽ ഒന്ന്, പിന്നിൽ രണ്ട്. ആകെ, മൂന്ന്!

ഇന്ത്യയിൽ, എൻ കെ ഫിറോദിയ, അങ്ങനെയൊരു വണ്ടിയുടെ ചിത്രം കണ്ടു. സാധനത്തിന് പകരം, സീറ്റ് വെച്ചു. പേരുമിട്ടു... ഓട്ടോറിക്ഷ!

അതായത്, നിങ്ങൾ ഇരിക്കുന്നത്, പണ്ട് സാധനം വെച്ചിരുന്ന സ്ഥലത്ത്. ഡ്രൈവർ പിടിക്കുന്നത്... ഇന്നും, സ്കൂട്ടറിന്റേത് പോലൊരു ഹാൻഡിൽ!
```

## Shots
1 driver's hands on the handlebar, a ghost steering wheel fades away. 2 passenger seat empties, big "?"; low orbit of three wheels. 3 top view: auto and small car turn side by side, circles 2.88 m and 4.6 m. 4 four-legged stool rocks, three-legged one stands; auto leans in a fast bend. 5 1948 Italy street: a scooter splits, its front half stays, two wheels and a load bed slide in; 1 + 2 = 3. 6 crates fade out, the red seat drops in, the canopy closes: today's auto. 7 pull back from the seat to the handlebar.

## Sources and accuracy
- Bajaj RE turning radius 2.88 m (kservico.com.ph; trucks.cardekho.com). Alto 2000-2012: 4.6 m (cardekho.com). The voice says "an old Alto".
- 1948 Ape: Vespa front section, two rear wheels, flat load bed (Piaggio press pages; Wikipedia: Piaggio Ape). Designer Corradino D'Ascanio, aeronautical engineer. Read through search summaries: the sites are blocked here.
- N. K. Firodia saw a picture of a goods three-wheeler, brought goods carriers from Piaggio, made a passenger version, coined "auto-rickshaw" (thebetterindia.com/170630; forbesindia.com 45015; swarajyamag.com). Sources disagree on the date (1947/48) and on brochure or trade paper, so the voice gives neither.
- Three contact points always define a plane: geometry. Three-wheelers tip more easily in fast bends (rollover studies).
- We do NOT say the goods-carrier origin is the only reason; cost and simplicity also matter.

## Production (31 Dec 2026)
- Voice: audio/inside02_three_wheels_gemini.wav, take B of three (65.52 s, one continuous take). Gemini's transcription found no wrong words. Take A: "ആൾട്ടോ" heard as "ഓട്ടോ". Take C: pitch falls from about 150 to 100 Hz by the end, so rejected.
- Film: tools/blender/wheels02.py (19 shots, reuses the auto31.py world), titles in wheels02_post.py, shot starts in build/inside02/shots.json. Render: build/inside02/run.sh.
- On-screen radius "2.9 m" is 2.88 m rounded; the drawn circles use 2.88 m and 4.6 m.
- The three-wheeler picture on the desk is our own render, not a historical photo.
- Lesson: when reusing auto31.py, switch off its 49 parking-lot copies (instance_type NONE); they sat on the auto, made dark stripes and doubled render time.
