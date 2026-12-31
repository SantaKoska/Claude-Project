#!/usr/bin/env python3
"""Gemini text-to-speech -> 24 kHz mono WAV. The API key is added by the environment's network secret (never stored here).
Usage: python3 tools/gemini_tts.py out.wav text.txt [--voice Charon] [--model gemini-2.5-flash-preview-tts] [--style "..."]  (--style "" sends the text alone, no style prompt: the owner's choice from 14 Dec 2026)"""
import argparse, base64, io, json, time, urllib.request, urllib.error, wave
STYLE = ('Read this Malayalam text as a calm, clear male explainer, warm and confident, at a natural pace. '
         'Pause briefly at commas, a full beat at every full stop, and longer at "...". Say every number exactly as written. Do not add or skip any words.')
ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('text')
ap.add_argument('--voice', default='Charon'); ap.add_argument('--model', default='gemini-2.5-flash-preview-tts'); ap.add_argument('--style', default=STYLE)
a = ap.parse_args()
txt = open(a.text).read().strip()
body = {'contents': [{'parts': [{'text': (a.style + '\n\n' + txt) if a.style else txt}]}],
        'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': a.voice}}}}}
url = f'https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent'
for k in range(6):
    try:
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
        d = json.load(urllib.request.urlopen(req, timeout=600)); break
    except urllib.error.HTTPError as e:
        full = e.read().decode(); print('HTTP', e.code, full[:300], flush=True)
        if 'PerDay' in full: raise SystemExit('daily voice limit reached (10 requests a day on the free tier, back at 1:30 PM IST)')   # retrying would not help
        if e.code not in (429, 500, 503): raise SystemExit(1)
        time.sleep(30 * (k + 1))
pcm = base64.b64decode(d['candidates'][0]['content']['parts'][0]['inlineData']['data'])
if pcm[:4] == b'RIFF':      # newer models send a whole WAV file with a provenance label (C2PA) after the sound: read only the sound, or the label is heard as a noise burst at the end
    with wave.open(io.BytesIO(pcm)) as r: assert (r.getnchannels(), r.getsampwidth(), r.getframerate()) == (1, 2, 24000); pcm = r.readframes(r.getnframes())
with wave.open(a.out, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
print(a.out, round(len(pcm) / 48000, 2), 's', a.voice, a.model)
