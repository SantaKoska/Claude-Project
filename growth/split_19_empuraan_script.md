# Split EP19 "ഒരു രൂപയുടെ കണക്ക്": Empuraan ₹268 crore

**Why this topic:** 7-day reach test (log, 16 Dec). The owner shared Brandology's SRK vs RDJ reel: a face and a VS setup in every frame, with sticker icons. We borrow the ideas (a face, a duel, stickers) inside our own split look, not their exact style. A Malayalam film, so Kerala viewers care. Dangal flopped with no face and a 2016 Hindi film.
**Length:** 64.5 s synced (plain Charon, takes a 29.5 s + b 32.3 s, 0.5 s gap, both clean −62 to −70 dB, STT word for word).
**Faces:** the page loads `assets/split19/mohanlal.jpg` and `assets/split19/prithviraj.jpg` (square crop, face centred) when they are listed in `assets/split19/credits_short.json`, e.g. `{"mohanlal": "PHOTO: … · CC BY-SA …", "prithviraj": "…"}`. Use credited Wikimedia Commons photos, not press photos. Then run `python3 build/mk_split19.py` and render.

## Hooks (hookscore)
| score | hook |
| --- | --- |
| 61.2 OK | ₹268 crore for Empuraan. Where did all that money actually go? |
| **51.6 OK (chosen)** | Empuraan made ₹268 crore, but Mohanlal took zero rupees upfront. So where did all that money go? (face + surprise + the question in the first breath; our real hits scored 44-48) |
| 49.2 WEAK | Empuraan made ₹268 crore. Mohanlal's upfront salary for it? Zero rupees. |
| 46.5 WEAK | Empuraan made ₹142 crore outside India. More than it made in all of India. (kept as the twist) |

## Numbers (reported figures; "EXAMPLE · APPROX." on screen)
| item | ₹ cr | source |
| --- | --- | --- |
| Worldwide gross | ≈ 268 (268.08) | Koimoi closing report |
| India gross / net | 125.83 / 106.64 | Koimoi |
| India tax (gross − net) | ≈ 19 | our sum from Koimoi |
| India after tax, shared by theatres and distributors | ≈ 107 | = India net |
| Kerala gross | ≈ 86 (86.30 at day 25, "under 87" final) | Pinkvilla |
| Overseas gross | ≈ 142 (142.25; Pinkvilla ≈ 145) | Koimoi |
| UAE | ≈ 54 (US$6.27 M × ≈ ₹85.5) | Pinkvilla (USD), our conversion |
| Budget | 150-180 (reports differ: 140, 150-175, 180) | Wikipedia, Koimoi, BoxOfficeIndia24 |
| Mohanlal / Prithviraj fee | no upfront fee; a share of profits | their pre-release statements (Madhyamam, 123telugu) |

## Voice text
```
എമ്പുരാൻ. മലയാള സിനിമയിലെ ഏറ്റവും വലിയ കളക്ഷൻ, ഏകദേശം ഇരുന്നൂറ്റി അറുപത്തിയെട്ട് കോടി രൂപ. പക്ഷേ, മോഹൻലാലിന്റെ മുൻകൂർ ശമ്പളം? പൂജ്യം രൂപ! അപ്പോൾ ആ പണമെല്ലാം എവിടെ പോയി? ഓൺലൈനിലെ റിപ്പോർട്ടുകൾ വെച്ച് ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
ആദ്യം ഇന്ത്യ. തിയേറ്ററുകളിൽ, ഏകദേശം നൂറ്റിയിരുപത്തിയാറ് കോടി. അതിൽ എൺപത്തിയാറ് കോടിയും കേരളത്തിൽ നിന്ന്. പത്തൊൻപത് കോടി, നികുതിയായി സർക്കാരിലേക്ക്. ബാക്കി, തിയേറ്ററുകളും വിതരണക്കാരും പങ്കിട്ടു.
ഇനി, ഒരു കൗതുകം. ഇന്ത്യക്ക് പുറത്ത് നിന്ന്, നൂറ്റിനാൽപ്പത്തിരണ്ട് കോടി! ഇന്ത്യയിലേതിനേക്കാൾ കൂടുതൽ. യു എ ഇയിൽ നിന്ന് മാത്രം, ഏകദേശം അമ്പത്തിനാല് കോടി.
അപ്പോൾ ലാലേട്ടനോ? മോഹൻലാലും പൃഥ്വിരാജും, മുൻകൂർ ശമ്പളം വാങ്ങിയില്ല. ആ പണം, സിനിമയ്ക്ക് തന്നെ ചെലവാക്കി. പകരം, ലാഭത്തിൽ നിന്ന് ഒരു പങ്ക്.
ബജറ്റ്, നൂറ്റമ്പത് മുതൽ നൂറ്റിയെൺപത് കോടി വരെ എന്നാണ് റിപ്പോർട്ടുകൾ. അതായത്, ലാലേട്ടന്റെ ശമ്പളം, ആ ബജറ്റിന് മുകളിൽ വരുന്ന ലാഭത്തിലാണ്.
ഇരുന്നൂറ്റി അറുപത്തിയെട്ട് കോടി... മോഹൻലാലിന്റെ മുൻകൂർ ശമ്പളം, പൂജ്യം.
```

## On screen
| beat | visual |
| --- | --- |
| hook | "എമ്പുരാൻ ₹268 കോടി" big from frame 0; Mohanlal stick man (face badge); a payslip "മുൻകൂർ ശമ്പളം ₹ ?" stamped red ₹0; red "അപ്പോൾ ₹268 കോടി എവിടെ?"; "online reports · our sums" |
| India | bars to scale: Kerala ₹86 cr, tax ₹19 cr (govt sticker), theatres + distributors ₹107 cr (theatre sticker); source line |
| twist | VS columns: India ₹126 cr vs outside India ₹142 cr; UAE ≈ ₹54 cr painted as a UAE-flag slice of the overseas column |
| fee | two stick men (Mohanlal, Prithviraj) with ₹0 badges; coins fly into a film-camera sticker "സിനിമയ്ക്ക് തന്നെ"; lime "പകരം: ലാഭത്തിൽ ഒരു പങ്ക്" |
| payoff | navy card: budget block ₹150-180 cr (reported), lime "ലാഭം ?" block above it with both faces; "PROFIT NOT PUBLISHED · THEATRE COLLECTIONS ONLY" |
| callback | the hook layout again, ₹0 stamp, EP 19 tag |

## Accuracy notes
- All collection figures are trade-tracker estimates; trackers differ by a few crore. We say "ഏകദേശം" and show "EXAMPLE · APPROX.".
- "No upfront fee, a share of profits" is what Mohanlal and Prithviraj said before release; the actual share isn't public, so the payoff shows "ലാഭം ?" and says the profit isn't published.
- We don't add OTT, satellite or music rights (not public); the footnote says theatre collections only.
- The India tax figure is gross minus net (GST plus any local tax), not an official tax receipt.

## Sources (searched 16 Dec 2026)
- Koimoi worldwide closing: https://www.koimoi.com/box-office/l2-empuraan-worldwide-box-office-closing-collection-mohanlal-lands-a-historic-success-for-malayalam-cinema/
- Pinkvilla overseas final: https://www.pinkvilla.com/entertainment/box-office/l2-empuraan-final-overseas-box-office-mohanlals-political-actioner-storms-historic-rs-145-crore-in-foreign-territories-1386729
- Pinkvilla Kerala final: https://www.pinkvilla.com/entertainment/box-office/l2-empuraan-final-kerala-box-office-mohanlal-prithviraj-sukumarans-actioner-set-to-wrap-theatrical-run-at-rs-87-crore-1385041
- BoxOfficeIndia24: https://www.boxofficeindia24.com/movie/l2-empuraan/box-office-collection
- No fee for Mohanlal and Prithviraj: https://madhyamamonline.com/entertainment/mohanlal-prithviraj-forgo-salaries-for-l2-empuraan-to-focus-on-quality-filmmaking-1392503 ; https://www.123telugu.com/mnews/l2e-empuraan-no-remuneration-for-mohanlal-and-prithviraj.html
- Budget range: https://en.wikipedia.org/wiki/L2:_Empuraan
- How gross, net and share work: https://www.sacnilk.com/news/net-gross-share-footfalls-how-indian-box-office-is-actually-counted
