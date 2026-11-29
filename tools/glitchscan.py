#!/usr/bin/env python3
"""Find stale-tile glitches in rendered frames: python3 tools/glitchscan.py build/<stem>/frames [threshold]
A frame is flagged when some 64x64 block differs strongly from BOTH neighbour frames while the
neighbours agree with each other there (a one-frame patch of an old scene). Scene cuts don't trigger it."""
import sys, glob
import numpy as np
from PIL import Image
fr = sorted(glob.glob(sys.argv[1] + '/f*.jpg')); TH = float(sys.argv[2]) if len(sys.argv) > 2 else 28
def load(f):
    a = np.asarray(Image.open(f).convert('L').resize((272, 480)), np.float32)
    return a.reshape(30, 16, 17, 16).mean((1, 3))  # 16x16 blocks at quarter res = 64x64 px
prev, cur = load(fr[0]), load(fr[1]); bad = []
for i in range(1, len(fr) - 1):
    nxt = load(fr[i + 1])
    dp, dn, pn = np.abs(cur - prev), np.abs(cur - nxt), np.abs(prev - nxt)
    m = (np.minimum(dp, dn) > TH) & (pn < TH / 3)
    if m.sum() >= 2: bad.append((i, int(m.sum())))
    prev, cur = cur, nxt
import json, os
json.dump([i for i, n in bad], open(os.path.join(sys.argv[1], '..', 'glitch.json'), 'w'))
print(f'{len(fr)} frames, {len(bad)} flagged')
for i, n in bad[:60]: print(f'  frame {i} ({i/30:.2f}s) blocks {n}')
sys.exit(1 if bad else 0)
