#!/usr/bin/env python3
"""Is the narrator the same person all the way through? Pitch, brightness and loudness in 5 s windows.
Usage: python3 tools/voice_check.py a.wav [b.wav ...]"""
import sys, wave, numpy as np
for p in sys.argv[1:]:
    w = wave.open(p); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    n = int(.04 * sr); F = []
    for i in range(0, len(a) - n, n):
        x = a[i:i+n] - a[i:i+n].mean(); r = np.sqrt((x**2).mean())
        if r < 500: continue
        c = np.correlate(x, x, 'full')[n-1:]; lo, hi = sr // 300, sr // 60; k = lo + int(np.argmax(c[lo:hi]))
        s = np.abs(np.fft.rfft(x * np.hanning(n))); f = np.fft.rfftfreq(n, 1 / sr)
        if c[k] > .4 * c[0]: F.append((i / sr, sr / k, (s * f).sum() / s.sum(), 20 * np.log10(r)))
    F = np.array(F); W = [F[(F[:, 0] >= t) & (F[:, 0] < t + 5)] for t in np.arange(0, len(a) / sr, 5)]; W = [np.median(x, 0) for x in W if len(x) > 15]
    P, B, L = (np.array([x[j] for x in W]) for j in (1, 2, 3))
    print(p.split('/')[-1], '%.1fs' % (len(a) / sr), '| pitch', *P.round().astype(int), '| spread %.1f semitones' % (12 * np.log2(P.max() / P.min())), '| brightness', *B.round(-1).astype(int), '| loud spread %.1f dB' % (L.max() - L.min()))
