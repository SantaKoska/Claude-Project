# Split EP30 (v2): ₹20 Thums Up (ഒരു രൂപയുടെ കണക്ക്)

Replaces the unbranded "cold drink" v1 (out/split30_cold_drink.mp4, do not post). Owner, 30 Dec 2026: name real brands; if a company objects we take the video down.

Hook (hookscore 84.4 STRONG): "Your ₹20 Thums Up: the sugar inside costs only ₹1."

## Narration (Gemini TTS Charon; takes p1 denoised, p2, p3b, p4; 62.0 s voice, ~64 s video: over the 55 s target, quota used up)
1. ഇരുപത് രൂപയുടെ ഒരു തംസ് അപ്പ്. അതിലെ പഞ്ചസാരയ്ക്ക്, വെറും ഒരു രൂപ! ലേബലും, ജി.എസ്.ടി നിരക്കും വെച്ച്, ഞങ്ങൾ കൂട്ടിയ ഏകദേശ കണക്കാണ്.
2. കുപ്പിയിലെ ലേബൽ പ്രകാരം, ഇരുനൂറ്റമ്പത് മില്ലിയിൽ, ഇരുപത്തിയാറ് ഗ്രാം പഞ്ചസാര. അതായത്, ആറര പഞ്ചസാരക്കട്ട! വില, ഒരു രൂപ. കടക്കാരന്, മൂന്ന് രൂപ. വിതരണവും വണ്ടിക്കൂലിയും, മൂന്ന് രൂപ. കുപ്പിയും ഗ്യാസും കമ്പനിയും, ഏകദേശം ഏഴ് രൂപ. ആകെ, പതിനാല് രൂപ. അപ്പോൾ, ബാക്കി ആറ് രൂപ എവിടെ?
3. ഇനി, ഒരു കൗതുകം. ആ ആറ് രൂപ, നികുതിയാണ്. കോൾഡ് ഡ്രിങ്കിന്റെ ജി.എസ്.ടി, നാൽപ്പത് ശതമാനം. ആഡംബര കാറിനും, സ്വകാര്യ വിമാനത്തിനും ഉള്ള, അതേ നിരക്ക്! പത്ത് രൂപയുടെ കാമ്പ കോള വാങ്ങിയാലും, അതേ നാൽപ്പത് ശതമാനം.
4. അതായത്, ഇരുപത് രൂപയുടെ തംസ് അപ്പിൽ, സർക്കാരിന്, ആറ് രൂപ. പഞ്ചസാരയ്ക്ക്, ഒരു രൂപ. നിങ്ങൾ കുടിക്കുന്ന മധുരത്തിന്റെ, ആറിരട്ടി നികുതി! ഇരുപത് രൂപയുടെ തംസ് അപ്പ്... പഞ്ചസാര ഒരു രൂപ, നികുതി ആറ് രൂപ.

## Facts
- Thums Up label (bigbasket / sipdirect listings): total sugars 10.4 g per 100 ml (all added) → 26 g in 250 ml ≈ 6.5 cubes of 4 g. 250 ml PET ≈ ₹20 (bigbasket 6-pack ₹120).
- Sugar ~₹40-50/kg → 26 g ≈ ₹1.
- GST 40% on sweetened aerated drinks (GST 2.0, from 22 Sep 2025), same slab as luxury cars, yachts, private aircraft. Inside MRP: ₹20 × 40/140 = ₹5.71; Campa ₹10 (200 ml) × 40/140 = ₹2.86.
- Campa Cola 200 ml at ₹10 (Business Today 2 Sep 2026, Value Research, Deccan Herald).
- Shop ₹3, distribution ₹3, bottle/gas/company ₹7: our estimates (trade-margin data ~15% each; Open Magazine ₹100-can breakdown), not Coca-Cola India's real figures. Said "ഏകദേശം" and shown as EXAMPLE · APPROX.

## Sources
- bigbasket: Thums Up 250 ml PET (nutrition panel, 6-pack price); sipdirect Thums Up listing.
- Down To Earth; ClearTax 40% GST list; Business Today (5 Sep 2025).
- Business Today (2 Sep 2026) Reliance ₹10 Campa; Value Research; Deccan Herald.
- Open Magazine ₹100 can breakdown (search summary).

## Build
- lib/thumsup3d.js (from cola3d.js): Thums Up label (blue, red stripes, white italic name), Campa 200 ml bottle (red label) that pops in for the twist; 6 sugar cubes; 20 coins.
- build/tu_ep.js, build/mk_tu.py, split30b.html. Frame 1 is still 3D; swap in the owner's phone photo when it arrives.
