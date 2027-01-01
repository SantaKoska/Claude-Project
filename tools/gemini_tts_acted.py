#!/usr/bin/env python3
"""Gemini 3.8 TTS with a direction for every line -> 24 kHz mono WAV. The API key is added by the environment's network secret (never stored here).
Usage: python3 tools/gemini_tts_acted.py out.wav lines.txt --voice Puck [--model gemini-3.8-flash-tts]
lines.txt: one turn per line, "direction | words to speak" (lines starting with # are ignored). The direction travels in speechMetadata.style and is performed, not spoken.
Never put directions in the text with this model: it reads them aloud, [brackets] included (found 31 Dec 2026). Sounds may go in the text: <breath> <sigh> <laugh> <short pause>."""
import argparse, base64, json, urllib.request, urllib.error, wave
ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('lines'); ap.add_argument('--voice', default='Puck'); ap.add_argument('--model', default='gemini-3.8-flash-tts'); a = ap.parse_args()
parts = []
for l in open(a.lines):
    if '|' in l and not l.startswith('#'): st, tx = l.split('|', 1); parts.append({'text': tx.strip(), 'speechMetadata': {'style': st.strip()}})
body = {'contents': [{'role': 'user', 'parts': parts}], 'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': a.voice}}}}}
try: d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{a.model}:generateContent', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'}), timeout=280))
except urllib.error.HTTPError as e:
    t = e.read().decode()
    try: j = json.loads(t)['error']; q = [(v.get('quotaId'), v.get('quotaValue')) for x in j.get('details', []) for v in x.get('violations', [])]; w = [x['retryDelay'] for x in j.get('details', []) if 'retryDelay' in x]; print('HTTP', e.code, q or j.get('message', '')[:400], 'retry after', w)
    except Exception: print('HTTP', e.code, t[:300])
    raise SystemExit(1)
c = d['candidates'][0]
if 'content' not in c: print('no audio:', c.get('finishReason'), json.dumps(d)[:300]); raise SystemExit(1)
pcm = b''.join(base64.b64decode(p['inlineData']['data']) for p in c['content']['parts'] if 'inlineData' in p)
if pcm[:4] == b'RIFF':   # the 3.8 models answer with a finished WAV (header + a C2PA credentials block at the end): keep it exactly as it is, never wrap it again
    open(a.out, 'wb').write(pcm)
else:
    with wave.open(a.out, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
print(a.out, round(len(pcm) / 48000, 2), 's', a.voice, a.model)
