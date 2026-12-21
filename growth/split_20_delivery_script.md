# DO NOT POST (duplicate of EP9 split_09_foodapp) · Split EP20: one chicken biryani on a delivery app (₹258 paid, ₹137 to the hotel)

Series: ഒരു രൂപയുടെ കണക്ക് (split). 7-day test format: big number from frame 0, a topic people argue about.
Voice: Gemini TTS, Charon, plain (two takes `build/split20/a.txt`, `b.txt`, joined with 0.5 s silence -> `audio/split20_gemini.wav`, 56.2 s). Page: `split20.html` (built by `build/mk_split20.py` from `build/split20_ep.js`).

## Hooks (virality hookscore)

| hook | score |
| --- | --- |
| ആപ്പിൽ ഒരു ബിരിയാണിക്ക് നിങ്ങൾ ₹258. ഹോട്ടലിന് കിട്ടുന്നത് ₹137 മാത്രം. | **75.1 STRONG (chosen)** |
| ആപ്പിൽ ബിരിയാണി വാങ്ങുമ്പോൾ ₹63 ഹോട്ടലിൽ എത്തുന്നില്ല | 63.7 |
| ഹോട്ടലിൽ ₹189, ആപ്പിൽ ₹258 | 48.0 |

## The model (EXAMPLE · APPROX., our own sum)

What you pay:

| item | ₹ |
| --- | --- |
| App menu price of the biryani | 200 |
| GST on food, 5% | 10 |
| Platform fee (₹17.58 incl. GST, Mar 2026) | ≈ 18 |
| Delivery fee (example; varies by distance, city, membership) | ≈ 30 |
| **Total** | **258** |

What the hotel keeps from the ₹200:

| item | ₹ |
| --- | --- |
| App commission (≈ 25%; reported range 15–35%) | 50 |
| GST on the commission (18%) | 9 |
| Payment gateway charge (≈ 2%) | 4 |
| **Hotel gets** (before food cost, staff, rent) | **137** |

Twist: the same biryani at the counter ≈ ₹180 (+5% GST = ₹189). Most restaurants list about 10% higher on apps (Jefferies 2022; JM Financial 2023 found 85%+ of restaurants price higher online). So the customer pays the commission: ₹258 − ₹189 = ₹69 ≈ "about ₹70 more" to eat at home.
On screen: app mark-up incl. GST ₹21 + platform fee ₹18 + delivery ≈ ₹30 = ₹69.

## Voice text

```
ആപ്പിൽ ഒരു ചിക്കൻ ബിരിയാണി. നിങ്ങൾ കൊടുക്കുന്നത്, ഏകദേശം ഇരുനൂറ്റി അൻപത്തിയെട്ട് രൂപ. പക്ഷേ, ഹോട്ടലിന് കിട്ടുന്നത്? വെറും നൂറ്റി മുപ്പത്തിയേഴ്! ഓൺലൈനിലെ കണക്കുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
ബിരിയാണിയുടെ ആപ്പ് വില, ഇരുനൂറ് രൂപ. അതിന്മേൽ, അഞ്ച് ശതമാനം ജി എസ് ടി, പത്ത് രൂപ. ആപ്പിന്റെ പ്ലാറ്റ്ഫോം ഫീ, പതിനെട്ട് രൂപ. ഡെലിവറി ഫീ, ഏകദേശം മുപ്പത്.
ഇനി ഹോട്ടലിന്റെ ഭാഗം. ആ ഇരുനൂറിൽ നിന്ന്, ആപ്പ് കമ്മീഷൻ, ഏകദേശം അൻപത്. അതിന്റെ ജി എസ് ടി, ഒൻപത്. പേയ്മെന്റ് ചാർജ്, നാല്. ബാക്കി, നൂറ്റി മുപ്പത്തിയേഴ്.
ഇനി, ഒരു കൗതുകം. അതേ ബിരിയാണി, ഹോട്ടലിൽ പോയി വാങ്ങിയാൽ, ഏകദേശം നൂറ്റിയെൺപത്. കാരണം, മിക്ക ഹോട്ടലുകളും ആപ്പിൽ പത്ത് ശതമാനത്തോളം വില കൂട്ടിയിടുന്നു. കമ്മീഷൻ, നിങ്ങൾ തന്നെ കൊടുക്കുന്നു.
അതായത്, വീട്ടിലിരുന്ന് കഴിക്കാൻ, ഏകദേശം എഴുപത് രൂപ അധികം.
ആപ്പിൽ ഇരുനൂറ്റി അൻപത്തിയെട്ട്... ഹോട്ടലിന്, നൂറ്റി മുപ്പത്തിയേഴ്.
```

## Accuracy notes

- No app is named on screen or in the voice; the phone is a generic order summary (no logos).
- Commission varies by restaurant, city and contract (15–35% reported); 25% is a mid example. Some contracts include the payment charge in the commission; we show it separately as a typical ~2% gateway cost.
- Delivery fees vary (free with memberships, higher for distance and rain surge). ₹30 is an example, marked "≈" on screen.
- Since 22 Sep 2025, delivery fees charged by apps attract 18% GST; we treat ₹30 as the all-in fee the customer sees.
- "Hotel gets ₹137" is before food cost, staff and rent, as the screen says ("ഇതിൽ നിന്നാണ് ചെലവെല്ലാം").
- Not every restaurant marks up app prices; "most" follows the JM Financial 85% finding.
- No drawn food: the order-line thumbnail is a plain plate icon; a real biryani photo replaces it if the owner sends one (`assets/split20/biryani.jpg` + credits_short.json).

## Sources

- menumanager.in, food-delivery commission guide 2026 (commission ranges)
- dineopen.com (commission 18–28% / 18–25%; 18% GST on commission)
- kaam.com (effective take 25–35% with ads and fees)
- dineomai (26–41% all-in in some contracts)
- startupfeed (platform fee ₹17.58 incl. GST, March 2026)
- Business Standard 2024 (commissions 22–35%; menus priced higher online)
- Inc42 on Jefferies 2022 (app prices ~10% higher than dine-in); JM Financial 2023 (85%+ of restaurants price higher online)
- caclubindia / Business Today (5% GST on restaurant food; 18% GST on delivery fees from 22 Sep 2025)
- alphareach / menuhelper blogs (rider pay ₹20–40 per order; context only, not on screen)
