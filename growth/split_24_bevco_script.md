# Split EP24 "ഒരു രൂപയുടെ കണക്ക്" (Christmas): where ₹1,000 of a Bevco bottle goes

Owner chose this over a Christmas-star split on 24 Dec 2026 (plum cake was EP15). A tax split, not promotion: generic bottle, no brand, the statutory warning "മദ്യപാനം ആരോഗ്യത്തിന് ഹാനികരം" on screen the whole time, no CTA.
Voice: Gemini TTS, Charon, plain, four short takes (pitch 126 / 119 / 141 / 118 Hz; take 4 re-voiced because "ആയിരത്തിൽ എഴുനൂറ്റി…" could be heard as ₹1,788; now "ആയിരം രൂപയിൽ, എഴുനൂറ്റി എൺപത്തിയെട്ട് രൂപയും"; floors −63 to −74 dB; STT word for word) -> `audio/bevco_gemini.wav` (51.1 s; synced 53.2 s). Page `split24.html` from `build/mk_bevco.py` + `build/bevco_ep.js`.

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| You pay ₹1,000 for a bottle at Bevco. ₹726 of it never reaches the company. It's tax. | **58.0 (chosen)** |
| This Christmas bottle costs ₹1,000. The liquor inside? Just ₹212. The rest is tax and Bevco. | 55.9 |
| ₹1,000 bottle, ₹212 bottle maker. Where does the other ₹788 go? | 49.2 |
| A ₹1,000 bottle from Bevco. The company that made it gets just ₹212. | 47.8 |

## Voice text

```
ക്രിസ്മസിന് ബെവ്കോയിൽ നിന്ന്, ആയിരം രൂപയുടെ ഒരു കുപ്പി. അതിൽ, എഴുനൂറ്റി ഇരുപത്തിയാറ് രൂപയും, നികുതിയാണ്! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
ഉണ്ടാക്കിയ കമ്പനിക്ക്, ഏകദേശം ഇരുനൂറ്റി പന്ത്രണ്ട് രൂപ. ബെവ്കോയുടെ ഗോഡൗണും ഷോപ്പും, അറുപത്തിരണ്ട്. പിന്നെ, ഇരുനൂറ്റി അൻപത്തിയൊന്ന് ശതമാനം വിൽപ്പന നികുതി, അറുനൂറ്റി എൺപത്തിയാറ്. ഒപ്പം, നാൽപ്പത് രൂപ സെസ്.
ഇനി, ഒരു കൗതുകം. കഴിഞ്ഞ ക്രിസ്മസിന്, നാല് ദിവസം കൊണ്ട്, ബെവ്കോ വിറ്റത്, മുന്നൂറ്റി മുപ്പത്തിരണ്ട് കോടി രൂപയുടെ മദ്യം. ഇതേ കണക്കിൽ, അതിൽ ഏകദേശം ഇരുനൂറ്റി നാൽപ്പത് കോടി, നികുതി.
ബെവ്കോയും സർക്കാരിന്റേത് തന്നെ. അതുകൂടി ചേർത്താൽ, ആയിരം രൂപയിൽ, എഴുനൂറ്റി എൺപത്തിയെട്ട് രൂപയും, സർക്കാരിലേക്ക്. ആയിരം രൂപയുടെ കുപ്പി... കമ്പനിക്ക്, ഇരുനൂറ്റി പന്ത്രണ്ട്.
```

## Our calculation (example: a ₹1,000 IMFL bottle at a Bevco outlet)

Assumed order: supplier's landed price → + Bevco warehouse margin 9% + shop margin 20% → + sales tax 251% on that → + social security cess ₹40.

| part | ₹ | how |
| --- | --- | --- |
| Cess | 40 | social security cess on bottles ₹1,000 and above (Kerala Budget 2023) |
| Sales tax | 686 | (1,000 − 40) − 960 / 3.51 = 960 − 273.5 |
| Bevco (warehouse + shop) | 62 | 273.5 − 273.5 / 1.29 |
| Company (supplier's landed price) | 212 | 273.5 / 1.29; includes the supplier's transport and any duty in its landed cost |
| **Tax** | **726** | sales tax + cess (72.6%) |
| **To the state** | **788** | tax + Bevco's margin (Bevco is a state PSU) |

Twist: ₹332.62 crore sold at Bevco in 22-25 Dec 2025; at the same 72.6% share ≈ ₹241 crore tax (our estimate; bottle mixes vary).

## Facts and sources

- Christmas 2025: ₹332.62 crore in four days (22-25 Dec), up ~19% from ₹279.54 crore; peak ₹114.45 crore on 24 Dec (Onmanorama, 26 Dec 2025) https://www.onmanorama.com/news/kerala/2025/12/26/kerala-liquor-sales-christmas.html ; (Siasat/IANS) https://www.siasat.com/keralites-gulped-liquor-worth-over-rs-332-crore-during-christmas-3316810/
- Sales tax on IMFL: 237% (landed cost up to ₹400) and 247% (above ₹400) in a Bevco price-list notice https://bevco.in/wp-content/uploads/REPORTS/2022/04/NOTICE/NOTICE___01-02-2021_Price-list-for-Units-other-than-KSBC-Retail-outlets.pdf ; raised by 4 points in Nov 2022 when the 5% turnover tax on distilleries was waived (ANI) https://www.aninews.in/news/national/general-news/price-of-imfl-set-to-rise-after-kerala-govt-nod20221123180944/ -> 251%
- Bevco margins on IMFL: 9% warehouse, 20% shop (Onmanorama, 26 Sep 2023) https://www.onmanorama.com/news/kerala/2023/09/26/price-of-foreign-made-liquor-goes-upby-12-percent-from-october-3.html
- Social security cess ₹20 (₹500-999) and ₹40 (₹1,000+) a bottle (Onmanorama, 3 Feb 2023) https://www.onmanorama.com/news/business/2023/02/03/kerala-budget-liquor-fuel-prices-hiked-cess.html ; (ThePrint) https://theprint.in/india/liquor-fuel-to-cost-more-in-kerala-social-security-cess-levied/1351695

## Accuracy notes

- The order in which margins, tax and cess stack is our reading of the reports; the exact split varies by brand and slab. The screen says "EXAMPLE · APPROX. · OUR CALCULATION".
- "Company ₹212" is the supplier's landed price (it also covers its transport and costs), not its profit.
- ₹240 crore applies this one bottle's tax share to all of Christmas sales: said as "ഇതേ കണക്കിൽ… ഏകദേശം".
- No brand, no tasting, no encouragement; statutory warning on screen throughout.
