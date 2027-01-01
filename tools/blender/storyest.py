#!/usr/bin/env python3
"""Before the voices exist: a guessed timing of one part, so that its shots can be staged and looked at.   storyest.py <story> <part>
The file is marked 'est'; storyrender.sh refuses to render a film from it. The real timing (storyvoice.py ... cut) overwrites it."""
import sys, os, re, json, wave, importlib
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..')); sys.path[:0] = [H, os.path.join(H, 'stories')]
from storyvoice import sents
story, part = sys.argv[1], int(sys.argv[2]); m = importlib.import_module(story); out = os.path.join(ROOT, 'build', story + str(part)); os.makedirs(out, exist_ok=True); f = os.path.join(out, 'timing.json')
if os.path.exists(f) and not json.load(open(f)).get('est'): sys.exit('real timing is already there: ' + f)
t = .10; L = []
for who, line, gap, d, o in m.PARTS[part]:
    SS = sents(line)
    for j, s in enumerate(SS):
        k = .060 * o.get('slow', 1.); s0 = t; W = []
        for w in s.split(): e = t + k * (len(w) + 1); W.append([w, round(t, 3), round(e, 3)]); t = e
        t += .10; L.append(dict(i=len(L), who=who, text=s, s=round(s0, 3), e=round(t, 3), words=W, ok=True)); t += gap if j == len(SS) - 1 else o.get('in_', .13)
json.dump(dict(dur=round(t, 2), lines=L, est=True), open(f, 'w'), indent=1); w = wave.open(os.path.join(out, 'voice_cut.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
import numpy as np; n = int(t * 48000); a = np.zeros(n); x = np.arange(n) / 48000
for l in L: q = (x > l['s']) & (x < l['e']); a[q] = .25 * np.abs(np.sin(x[q] * 14))
w.writeframes((a * 32767).astype(np.int16).tobytes()); w.close(); print(story, part, len(L), 'sentences', round(t, 2), 's (guessed)')
for l in L: print(l['i'], l['who'], l['s'], l['text'])
