# Split EP21 "ഒരു രൂപയുടെ കണക്ക്": the multiplex popcorn (where ₹300 goes)

Owner asked for the next split (18 Dec 2026). Topic check against all past episodes: popcorn not done (EP2 cinema ticket split the ticket, not the food counter).
Voice: Gemini TTS, Charon, plain, three short takes (pitch 120 / 122 / 146 Hz; take 1 denoised with afftdn + gate after its floor read −53 dB; STT word for word) -> `audio/popcorn_gemini.wav` (54.3 s; synced 56.45 s). Page `split21.html` from `build/mk_popcorn.py` + `build/popcorn_ep.js`. Last four phrases re-timed by hand (sync had shifted them by one island; checked with STT of each island).
No drawn food (owner rule): an empty striped tub only. A real popcorn photo can replace it if the owner sends one (`assets/split21/<name>.jpg` + credits_short.json).

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| For every ₹100 of popcorn, the theatre keeps ₹78. From a ticket, only ₹55. | 58.5 (used as the twist) |
| A multiplex popcorn costs about ₹300. The corn, oil and tub inside it? Just ₹61. | **57.2 (chosen: the known price + the surprise, the series hook pattern)** |
| ₹300 popcorn, ₹61 of ingredients. Where does the other ₹239 go? | 49.2 |

## Voice text

```
മൾട്ടിപ്ലക്സിലെ ഒരു പോപ്കോൺ, ഏകദേശം മുന്നൂറ് രൂപ. അതിൽ, ചോളവും എണ്ണയും ടബ്ബും എല്ലാം കൂടി, വെറും അറുപത്തിയൊന്ന് രൂപ! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
ആദ്യം, അഞ്ച് ശതമാനം ജി എസ് ടി, പതിനാല് രൂപ. പിന്നെ, ചേരുവകൾ. പി വി ആർ ഐനോക്സിന്റെ കണക്കിൽ, ഭക്ഷണ വിൽപ്പനയുടെ ഇരുപത്തിയൊന്നര ശതമാനം മാത്രമാണ് ചെലവ്. അതായത്, ഏകദേശം അറുപത്തിയൊന്ന്. ബാക്കി, ഇരുനൂറ്റി ഇരുപത്തിയഞ്ച്, തിയേറ്ററിന്. ശമ്പളവും വാടകയും കറന്റും, ഇതിൽ നിന്നാണ്.
ഇനി, ഒരു കൗതുകം. ടിക്കറ്റിന്റെ ഓരോ നൂറ് രൂപയിലും, ഏകദേശം നാൽപ്പത്തിയഞ്ച്, സിനിമയുടെ വിതരണക്കാർക്ക്. പോപ്കോണിന്റെ നൂറിൽ, എഴുപത്തിയെട്ടും തിയേറ്ററിന് തന്നെ. ഒരാൾ ശരാശരി ഭക്ഷണത്തിന് ചെലവാക്കുന്നത്, നൂറ്റി നാൽപ്പത്തിയേഴ് രൂപ. ടിക്കറ്റിന്റെ പകുതിയോളം. മുന്നൂറ് രൂപയുടെ പോപ്കോൺ... ചേരുവകൾക്ക്, അറുപത്തിയൊന്ന്.
```

## Our calculation (example ₹300 tub)

| part | ₹ | how |
| --- | --- | --- |
| GST | 14 | 5% inclusive: 300 × 5/105 = 14.3 |
| Ingredients (corn, oil, salt, tub) | 61 | 21.5% of the net ₹286 (PVR INOX cost of F&B sold, Q2 FY27) |
| Theatre's share before staff, rent, power | 225 | 286 − 61 |

Twist per ₹100: ticket ≈ ₹45 film hire to distributors (≈ 45% of net box office, management guidance) so ≈ ₹55 stays; popcorn ≈ ₹22 cost so ≈ ₹78 stays (gross, before overheads).

## Facts (checked against the sources)

| claim | source |
| --- | --- |
| Popcorn price ≈ ₹300 (example) | PVR INOX MD: popcorn "starts at ₹159" (Dec 2025); Bengaluru multiplex reports ₹420-570 for large tubs; ₹300 is a mid example, said as "ഏകദേശം" |
| Popcorn sold loose in a cinema: 5% GST | GST Council (Dec 2024 clarification: restaurant-service rate in cinemas); since 22 Sep 2025 all popcorn 5% |
| F&B cost ≈ 21.5% of F&B revenue | PVR INOX Q2 FY27 results / investor presentation (cost of food and beverages sold) |
| Film hire ≈ 45% of net box office | PVR INOX management guidance, via brokerage notes |
| Average ticket ≈ ₹280, F&B spend per head ≈ ₹147 (FY26) | PVR INOX FY26 annual results (ATP and SPH) |
| Kernels ₹120-150/kg wholesale, tubs ₹9-12 | B2B listings (IndiaMART); cross-check that ₹61 covers ingredients + packaging |

## Accuracy notes

- "EXAMPLE · APPROX. · OUR CALCULATION" on screen in every money scene; the voice says it is our sum from online figures.
- The ₹225 is before staff, rent and electricity (said in the voice), not profit.
- Per-₹100 figures are rounded company-wide averages, not one theatre's numbers.
- No brand on the tub; PVR INOX named only as the source of the averages.
