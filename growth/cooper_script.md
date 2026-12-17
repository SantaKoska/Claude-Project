# D.B. Cooper: the real story behind Loki's "flashback" (story reel)

Owner's request (17 Dec 2026): Marvel's Loki showed Loki as D.B. Cooper; who was the real one, and what's the story?
Format: our way (hook-twist). Small cause -> giant effect in the first breath, then how, a silence beat (the jump), one twist (the name was never his), payoff + callback to Loki.
Voice: Gemini TTS, Charon, plain. Two takes (`build/cooper_voice/a.txt`, `b.txt`), joined with 0.6 s silence -> `audio/cooper_gemini.wav` (62.5 s; synced 64.6 s). Noise floor −69 to −77 dB; STT matches word for word.
Page: `cooper.html`, built by `build/mk_cooper.py` from split11 + `build/cooper_ep.js` (night-sky look; no on-screen captions).

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| He paid $18 for a plane ticket and got off halfway, in the sky, with $200,000. | **59.5 OK (chosen; Loki named in the second breath)** |
| A man hijacked a plane, jumped into the night sky with $200,000, and was never seen again. | 47.2 |
| In Marvel's Loki, Loki was D.B. Cooper. But the real D.B. Cooper? 55 years, nobody knows. | 33.0 |

## Voice text

```
പതിനെട്ട് ഡോളറിന് ഒരു വിമാന ടിക്കറ്റ്. പക്ഷേ, അയാൾ ഇറങ്ങിയത് പാതിവഴിയിൽ, ആകാശത്ത്, രണ്ട് ലക്ഷം ഡോളറുമായി! മാർവൽ പറയുന്നു, അത് ലോകി ആയിരുന്നു. യഥാർത്ഥത്തിൽ ആര്? ഇന്നും ആർക്കും അറിയില്ല.
ആയിരത്തി തൊള്ളായിരത്തി എഴുപത്തിയൊന്ന്, അമേരിക്ക. ഡാൻ കൂപ്പർ എന്ന യാത്രക്കാരൻ, എയർ ഹോസ്റ്റസിന് ഒരു കുറിപ്പ് കൊടുത്തു. എന്റെ ബ്രീഫ്കേസിൽ ബോംബുണ്ട്.
ആവശ്യം, രണ്ട് ലക്ഷം ഡോളർ, നാല് പാരച്യൂട്ടുകൾ. എല്ലാം കിട്ടി. രാത്രി, വിമാനം വീണ്ടും പറക്കുമ്പോൾ, അയാൾ പിന്നിലെ പടികൾ തുറന്നു... ഇരുട്ടിലേക്ക് ചാടി.
പിന്നെ, ആരും അയാളെ കണ്ടിട്ടില്ല.
ഒൻപത് വർഷം കഴിഞ്ഞ്, ഒരു എട്ട് വയസ്സുകാരൻ പുഴക്കരയിലെ മണലിൽ നിന്ന് കണ്ടെത്തി, കൂപ്പറിന്റെ അയ്യായിരത്തി എണ്ണൂറ് ഡോളർ.
ഇനി, ഒരു കൗതുകം. ഡി ബി കൂപ്പർ എന്ന പേര് പോലും, ഒരു റിപ്പോർട്ടറുടെ തെറ്റാണ്. അയാൾ പറഞ്ഞത്, ഡാൻ കൂപ്പർ എന്ന് മാത്രം.
രണ്ടായിരത്തി പതിനാറിൽ, എഫ് ബി ഐ അന്വേഷണം നിർത്തി. മാർവലിന്റെ ഉത്തരം, ലോകി. യഥാർത്ഥ ഉത്തരം... ഇന്നും ആകാശത്ത് തന്നെ.
```

## Facts used (and where from)

| claim | source |
| --- | --- |
| 24 Nov 1971, Northwest Orient Flight 305, Boeing 727, Portland -> Seattle | Wikipedia "D. B. Cooper"; Biography.com; History.com |
| Bought a one-way ticket for $18.52 in cash as "Dan Cooper" | Wikipedia; HistoryLink |
| Handed a note to the flight attendant saying he had a bomb in his briefcase | History.com; Biography.com |
| Demanded $200,000 and four parachutes; got them at Seattle; passengers released | FBI (archived NORJAK page); History.com |
| Jumped from the aft airstair at night during the flight south (toward Reno/Mexico) over SW Washington | FBI (archived); Wikipedia |
| Never identified or found | FBI 2016 press release |
| Feb 1980: Brian Ingram, 8, found about $5,800 of the ransom on Tena Bar, Columbia River; serial numbers matched | HistoryLink 23059; Coin World; NBC News |
| "D.B." came from a press/wire-service mistake; he gave the name Dan Cooper | Biography.com; FBI ("a myth created by the press") |
| FBI stopped actively investigating in July 2016 | FBI Seattle press release 12 Jul 2016; NPR |
| Loki S1E1 "Glorious Purpose" (2021) shows Loki as D.B. Cooper ("lost a bet with Thor") | SYFY; Den of Geek; TVLine |
| "55 years": 1971 -> 2026 | arithmetic |

## Accuracy notes

- On screen "$18" in the title is rounded; the ticket card shows the real fare $18.52.
- The note's wording is paraphrased (reported as "Miss, I have a bomb..." in accounts); the card shows "I HAVE A BOMB IN MY BRIEFCASE", the gist all sources agree on.
- We don't name suspects (McCoy, Christiansen and others were never confirmed).
- The plane art is a generic 727 shape with no airline livery.
- Photos (owner to supply, then credit): the FBI composite sketch (public domain, FBI), a Loki S1E1 still (Disney, owner's call), the 1980 ransom bills (FBI photo, public domain).

## Sources

- https://en.wikipedia.org/wiki/D._B._Cooper
- https://www.fbi.gov/seattle/press-releases/2016/update-on-investigation-of-1971-hijacking-by-d.b.-cooper
- https://www.history.com/articles/who-was-d-b-cooper
- https://www.biography.com/crime/db-cooper
- https://www.historylink.org/file/23059
- https://www.npr.org/sections/thetwo-way/2016/07/13/485839902/fbi-is-giving-up-on-solving-the-mystery-of-d-b-cooper
- https://www.syfy.com/syfy-wire/loki-solves-db-cooper-mystery-in-first-episode
- https://www.denofgeek.com/tv/loki-db-cooper-case/
- https://en.wikipedia.org/wiki/Cooper_vane (context; not in the final voice)
