#!/usr/bin/env python3
"""Local narration with OmniVoice, the way VoiceStudio's audiobook mode does it:
one clip per sentence (never per phrase, never one long take), then joined with
designed pauses, so full stops and "..." really pause.

Usage:
  python3 tools/tts_omni.py SCRIPT.md OUT.wav [--ref REF.wav --ref-text "..."] [--speed 0.95]

SCRIPT.md: the first ``` block is read (the ElevenLabs paste block); blank lines = paragraphs.
Pauses (seconds): after "..." 0.75, after . 0.45, after ! or ? 0.5, end of paragraph 0.9.
Licence note: the OmniVoice weights are CC-BY-NC (non-commercial).
"""
import argparse, re, sys, time
import numpy as np, soundfile as sf, torch

ap = argparse.ArgumentParser()
ap.add_argument('script'); ap.add_argument('out')
ap.add_argument('--ref'); ap.add_argument('--ref-text')
ap.add_argument('--speed', type=float, default=0.95)
ap.add_argument('--steps', type=int, default=64)
ap.add_argument('--only', type=int, default=0, help='only the first N sentences (test)')
a = ap.parse_args()

src = open(a.script, encoding='utf-8').read()
m = re.search(r'```\n(.*?)```', src, re.S)
body = (m.group(1) if m else src).strip()
paras = [p.strip() for p in re.split(r'\n\s*\n', body) if p.strip()]

PAUSE = {'...': .75, '.': .45, '!': .5, '?': .5}
items = []   # (sentence, pause after)
for p in paras:
    sents = [s.strip() for s in re.findall(r'.+?(?:\.\.\.|[.!?])(?=\s|$)|.+$', p.replace('\n', ' ')) if s.strip()]
    for i, s in enumerate(sents):
        end = '...' if s.endswith('...') else s[-1]
        pause = PAUSE.get(end, .35)
        if i == len(sents) - 1: pause = max(pause, .9)
        items.append((s, pause))
if a.only: items = items[:a.only]

from omnivoice.models.omnivoice import OmniVoice, OmniVoiceGenerationConfig
torch.set_num_threads(4)
model = OmniVoice.from_pretrained('k2-fsa/OmniVoice')
sr = getattr(model, 'sampling_rate', None) or getattr(getattr(model, 'config', None), 'sampling_rate', 24000)
cfg = OmniVoiceGenerationConfig(num_step=a.steps)
prompt = model.create_voice_clone_prompt(a.ref, ref_text=a.ref_text) if a.ref else None
out = [np.zeros(int(.25 * sr), np.float32)]
t0 = time.time()
for k, (s, pause) in enumerate(items):
    kw = dict(text=s, language='ml', speed=a.speed, generation_config=cfg)
    if prompt is not None: kw['voice_clone_prompt'] = prompt
    else: kw['instruct'] = 'male, low pitch, calm narrator'
    wav = np.asarray(model.generate(**kw)[0], np.float32).reshape(-1)
    out += [wav, np.zeros(int(pause * sr), np.float32)]
    print(f'{k + 1}/{len(items)}  {len(wav) / sr:5.2f}s  +{pause:.2f}  {s}', flush=True)
y = np.concatenate(out); y = y / max(1e-6, np.abs(y).max()) * .89
sf.write(a.out, y, sr)
print(f'wrote {a.out}: {len(y) / sr:.1f} s audio in {time.time() - t0:.0f} s', file=sys.stderr)
