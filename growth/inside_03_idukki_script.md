# അകത്ത് EP3: Idukki dam has no shutters (script, 31 Dec 2026)

Hook (73.0 STRONG): "In 2018 you saw Idukki dam's shutters open. You didn't. That dam has zero shutters."
Title (100/100): ഇടുക്കി ഡാമിന് ഷട്ടർ ഇല്ല! പിന്നെ 2018-ൽ കണ്ടത്?

## Voice (one take, gemini-3.8-flash-tts, Charon, no style prompt; about 65-75 s)
```
രണ്ടായിരത്തി പതിനെട്ടിൽ, ഇടുക്കി ഡാമിന്റെ ഷട്ടർ തുറക്കുന്നത്, നിങ്ങൾ ടിവിയിൽ കണ്ടോ? ഇല്ല! കാരണം, ആ ഡാമിന്, ഒരു ഷട്ടർ പോലും ഇല്ല!

പിന്നെ, നമ്മൾ കണ്ടത് എന്താണ്? ഷട്ടറില്ലാത്ത ഡാമിലെ വെള്ളം, എങ്ങോട്ട് പോകും?

ആദ്യം, ഈ മതിൽ നോക്കൂ. ഉയരം, നൂറ്റി അറുപത്തിയൊമ്പത് മീറ്ററോളം. പക്ഷേ, ഏറ്റവും താഴെ, കനം ഇരുപത് മീറ്ററോളം മാത്രം!

ഇത്ര മെലിഞ്ഞ മതിൽ, ഒരു തടാകത്തെ എങ്ങനെ പിടിച്ചുനിർത്തും? രഹസ്യം, ഈ വളവിലാണ്. വെള്ളം തള്ളുമ്പോൾ, ആ ഭാരത്തിന്റെ വലിയൊരു പങ്ക്, രണ്ട് വശത്തെ മലകളിലേക്ക് പോകും. കുറവൻ മലയും, കുറത്തി മലയും. ശരിക്കും, ഡാമിനെ താങ്ങുന്നത്, ആ മലകളാണ്!

ഇനി, ടിവിയിൽ കണ്ട ഷട്ടറുകൾ. അത്, തൊട്ടടുത്തുള്ള, ചെറുതോണി ഡാമിന്റേതാണ്! അഞ്ച് ഷട്ടറും, അവിടെ. തടാകം ഒന്ന്, പക്ഷേ ഡാം, മൂന്ന്!

മൂന്നാമത്തേത്, കുളമാവ്. ആ ഭാഗത്ത് നിന്ന്, വെള്ളം മലയ്ക്കുള്ളിലേക്ക് കയറും. രണ്ട് കിലോമീറ്റർ തുരങ്കം. പിന്നെ, കുത്തനെ താഴേക്ക്. മൂലമറ്റത്ത്, ഭൂമിക്കടിയിൽ, ഒരു പവർ ഹൗസ്!

അതായത്, വെള്ളം തുറന്നുവിടുന്നത്, ചെറുതോണി. കറന്റ് ഉണ്ടാക്കുന്നത്, മൂലമറ്റം. ഇടുക്കി ഡാമിന്, ഒറ്റ ജോലി മാത്രം... അനങ്ങാതെ, പിടിച്ചുനിൽക്കുക!
```

## Shots
1 rain, an old TV shows shutters open; the picture freezes and the real arch dam rises: a smooth wall, no gates. 2 the camera flies along the empty wall, a big "0". 3 the dam in section: 168.9 m high, about 20 m thick at the foot, a bus for scale. 4 a flat card bends under a push, a curved card between two books holds; dissolve to blue arrows on the dam running into both hills. 5 fly over the ridge to Cheruthoni, five shutters lift one by one. 6 map from above: one lake, three dams light up. 7 the mountain cut open: tunnel, steep shaft, underground hall, six turbines spin. 8 lights come on in Kerala at night; back to the silent wall.

## Sources and accuracy
- No shutters on the Idukki arch dam; all five are on Cheruthoni: onmanorama.com 2021/10/19 and 2017/12/14; idukki.nic.in Cheruthoni page.
- August 2018: all five Cheruthoni shutters open, 7.5 lakh litres a second: onmanorama.com 2018/08/08. The voice names only the year.
- Height 168.91 m (KSEB; Encardio gives 169.16 m). Thickness 7.62 m at the top, 19.81 m at the bottom, confirmed by structurae.net, a ResearchGate paper (352816249, Dynamic Analysis of Idukki Arch Dam) and Wikipedia. Heights in sources run from about 167.7 to 169.2 m, so the voice says "about 169". A 2017 report (scribd 404087241) says the arch saved about 60% of the concrete of a gravity dam this high; weaker source, not used.
- The curve sends much of the water load into the rock on both sides: infralens.in, theprayasindia.com, arch dam principle. It is "much of" the load, not all of it.
- Three dams, one lake (Idukki, Cheruthoni, Kulamavu): keralatourism.org, idukki.nic.in. Two small saddle dams also exist, so "three" means the three main dams.
- Power tunnel 2,027 m, pressure shaft about 975 m, underground power house at Moolamattom, 6 x 130 MW = 780 MW: project pages and Wikipedia.
- Left out on purpose: Kolumban's story (tribe and dates differ between sources), the drop in metres and the meaning of the name (not confirmed).

## Production notes (31 Dec 2026)
- Voice: take A of three, `audio/inside03_idukki_gemini.wav` (69.94 s, never re-cut). Every word checked right; the steadiest pitch and loudness of the three.
- Real ground: AWS terrain tiles (SRTM) and Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data). Prepared by `build/inside03/geo/get.py` and `prep.py`; lake level set to 731 m (2,400 ft).
- Dam positions from Wikipedia: Idukki 9.84278, 76.97611; Cheruthoni 9.84528, 76.96694; Kulamavu 9.80294, 76.89611 (moved about 1 km west to the wall seen on the satellite picture).
- The arch wall uses the sourced sizes: about 169 m high, 7.62 m thick at the top, 19.81 m at the foot. The curve's radius is our own estimate from the crest length. The gorge at the wall is shaped by us to meet the arch.
- The mountain cut and the power house hall are drawings ("NOT TO SCALE" on screen).
- Scene `tools/blender/idukki03.py` (22 shots, `build/inside03/shots.json`), titles `tools/blender/idukki03_post.py`, sound cues `build/inside03/sfx.json`.
- Opening picture: Cheruthoni's five open shutters inside a TV frame, with the words "ഇത് ഇടുക്കി ഡാം അല്ല!" (This is not Idukki dam). True, and it makes people wait for the answer.
- Hill labels checked against terrain data: the hill on the north-west side (towards Cheruthoni) peaks at about 832 m, matching Kuravan (839 m in KSEB's figures); the south-east hill climbs past 915 m, matching Kurathi (925 m). No written source naming the sides was found.
- 31 Dec evening fixes: burnt sun spot on the lake removed (shot 7), ground no longer pokes through the Kulamavu wall, trees and bushes on the bare valley floors, clean waterline at the dams.
