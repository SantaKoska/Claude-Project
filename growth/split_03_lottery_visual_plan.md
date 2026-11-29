# Split EP3 (₹50 lottery ticket): visual plan

Series look (owner, 26 Nov): white tile wall with palms, lime highlight-bar titles, navy cards and pills, navy caption box (Baloo Chettan 2) with lime karaoke words, one credited real photo in a white frame, slide transitions. Built on the EP2 page (split02.html): the object splits into labelled cost layers while the "₹50 ൽ ബാക്കി" card counts down.

| beat | shot |
| --- | --- |
| hook (0-10.7 s) | bright first frame: "ഒരു ലോട്ടറി ടിക്കറ്റ് / ₹50" title bar over a large ticket of our own design (pink guilloche paper, "LOTTERY" band, ₹50, 1st prize ₹1 കോടി, serial, barcode, "SAMPLE · OUR DESIGN"; no official artwork or logo); slow push-in; "1ST PRIZE · ₹1 കോടി" pill, then "₹50 → എങ്ങോട്ട്?"; flash + hit as the ticket slides left and splits |
| GST | top layer turns blue, label "GST 40% ≈ ₹14", coin sfx, card ₹50 → ₹35.71; camera pushes up |
| seller | orange layer "ടിക്കറ്റ് ചേട്ടൻ ≈ ₹7"; real photo pops in a white frame (Lottery seller in Mattancherry, Fort Kochi, SerChevalerie, CC BY-SA 4.0, credited on screen) |
| rest | violet layer "സമ്മാനം, ഏജന്റ് ≈ ₹27"; card drops to ₹2.00; upper layers dim (silence beat) |
| twist | the thin bottom layer glows lime "വകുപ്പിന്റെ ലാഭം ≈ ₹2"; macro push-in on it; slide to a navy card: GST bar vs profit bar, "7×" slams on "ഏഴിരട്ടി" |
| draw | slide: "ഒരു നറുക്കെടുപ്പ്" counter 0 → 1,08,00,000 with a grid of tickets filling; on "ഒരെണ്ണം" all dim except one lime ticket + "1ST PRIZE · ഒരെണ്ണം" |
| day | slide: "₹700 ÷ ₹7", counter to 100 TICKETS with a 10×10 grid filling; "OUR EXAMPLE · NOT ANY SELLER'S INCOME" |
| callback | slide back to the whole ticket; "₹14 TAX" stamp slams on "നികുതി"; title "എന്നും ജയിക്കുന്നത് / നികുതി"; series pill EP 3 |

Determinism: every number on screen is computed from t in render() (no text tweens); camera tweens clipped (CAMTW). Checks: tools/stride.js (now generic) 0 mismatches; render.js runs tools/glitchscan.py.
Skipped: 3D (series look is polished flat vector by the owner's choice); official ticket images (copyright/logo).
