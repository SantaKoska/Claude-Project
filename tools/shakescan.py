#!/usr/bin/env python3
"""Picture shake per shot: python3 tools/shakescan.py <frames dir> <shots.json> [fps]
Tracks four patches from frame to frame and reports how much the movement changes direction (px at 1080 wide).
A smooth camera gives about 0-4; above ~12 in most patches means the picture buzzes."""
import sys, json, glob
import numpy as np
from PIL import Image
D, SJ = sys.argv[1:3]; FPS = float(sys.argv[3]) if len(sys.argv) > 3 else 24; S = json.load(open(SJ)); N = len(glob.glob(D + '/f*.jpg'))
_w = Image.open(f'{D}/f{0:05d}.jpg').size; SZ = (480, 270) if _w[0] > _w[1] else (270, 480); PT = ((60, 60), (60, 340), (140, 200), (180, 330)) if _w[0] > _w[1] else ((150, 40), (150, 170), (260, 100), (360, 60))
ld = lambda i: np.asarray(Image.open(f'{D}/f{i:05d}.jpg').convert('L').resize(SZ, Image.BOX), np.float32)
def tr(p, q, y, x, s=56, r=12):
    P = p[y:y + s, x:x + s]
    if P.std() < 6: return None
    w = np.lib.stride_tricks.sliding_window_view(q[y - r:y + s + r, x - r:x + s + r], (s, s)); e = np.abs(w - P).mean((2, 3)); j, i = np.unravel_index(e.argmin(), e.shape); return ((j - r) * 4, (i - r) * 4)
for k, a in enumerate(S):
    b = S[k + 1] if k + 1 < len(S) else N / FPS; f0, f1 = int(np.ceil(a * FPS)) + 2, min(N - 1, int(b * FPS) - 2); m = f0 + max(0, (f1 - f0 - 14) // 2); F = [ld(i) for i in range(m, min(f1, m + 14))]; out = []
    for y, x in PT:
        v = [tr(p, q, y, x) for p, q in zip(F, F[1:])]
        out.append(None if any(z is None for z in v) else round(float(np.abs(np.diff(np.array(v), axis=0)).max(1).mean()), 1))
    print('shot', k + 1, 'frames', m, '-', m + 14, 'change per frame', out)
