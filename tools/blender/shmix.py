# The Boy With No Shadow EP1: score, sound design and master. python3 tools/blender/shmix.py  -> build/shadow/mix.wav (needs: pip install scipy)
# Music is written for the picture (one part per story beat); real sounds are the CC0 recordings in assets/sfx_cc0.
import os, sys, json, subprocess, re, functools
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); B = os.path.join(ROOT, 'build', 'shadow'); SR = 48000; rng = np.random.default_rng(12)
TM = json.load(open(os.path.join(B, 'timing.json'))); L = TM['lines']; DUR = TM['dur'] + .15; N = int(DUR * SR); S_ = lambda i: L[i]['s']; E_ = lambda i: L[i]['e']
def dec(p, ch=1): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
tt = lambda d: np.arange(int(d * SR)) / SR; hz = lambda n: 440 * 2 ** ((n - 69) / 12)
lp = lambda x, f, o=2: sosfilt(butter(o, min(f, 23000) / (SR / 2), 'low', output='sos'), x); hp = lambda x, f, o=2: sosfilt(butter(o, f / (SR / 2), 'high', output='sos'), x)
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a / (SR / 2), b / (SR / 2)], 'band', output='sos'), x); noise = lambda d: rng.standard_normal(int(d * SR))
class Bus:
    def __init__(s): s.b = np.zeros((2, N + 8 * SR))
    def add(s, x, t, g=1., pan=0.):
        i = int(t * SR); x = x[max(0, -i):]; i = max(0, i); n = min(len(x), s.b.shape[1] - i)
        if n <= 0: return
        l, r = np.cos((pan + 1) * np.pi / 4) * 1.414, np.sin((pan + 1) * np.pi / 4) * 1.414; s.b[0, i:i + n] += x[:n] * g * l; s.b[1, i:i + n] += x[:n] * g * r
MU, RV, FX, FR = Bus(), Bus(), Bus(), Bus()      # music dry, music to reverb, effects dry, effects to reverb
def M(x, t, g=1., pan=0., rv=.35): MU.add(x, t, g, pan); RV.add(x, t, g * rv, pan)
def X(x, t, g=1., pan=0., rv=.15): FX.add(x, t, g, pan); FR.add(x, t, g * rv, pan)
# ---------------------------------------------------------------- instruments
saw = lambda f, t, ph=0.: 2 * ((f * t + ph) % 1) - 1
@functools.lru_cache(None)
def stac(n, br=1.):        # short bowed string section
    t = tt(.26); x = sum(saw(hz(n) * 2 ** (c / 1200), t, i * .37) for i, c in enumerate((-9, -3, 4, 10))) / 4; x = lp(x, 900 + 2600 * br) + .15 * hp(noise(.26), 3000) * np.exp(-t * 60); return x * np.minimum(t / .006, 1) * np.exp(-t * 11)
@functools.lru_cache(None)
def pizz(n): t = tt(.5); f = hz(n); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + .25 * np.sin(6 * np.pi * f * t) * np.exp(-t * 18)) * np.exp(-t * 9) * np.minimum(t / .002, 1)
@functools.lru_cache(None)
def piano(n): t = tt(2.6); f = hz(n); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 1.7), (2.001, .5, 2.8), (3.003, .22, 4.2), (4.01, .1, 7), (5.02, .05, 9))) * np.minimum(t / .003, 1)
@functools.lru_cache(None)
def bell(n): t = tt(2.8); f = hz(n); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 2), (2.76, .35, 4), (5.4, .14, 8))) * np.minimum(t / .002, 1)
def pad(notes, d, cut=1100, a=.5, r=.7, vib=0.):
    t = tt(d + r); o = np.zeros((2, len(t)))
    for n in notes:
        for i, c in enumerate((-11, -4, 5, 12)): o[i % 2] += saw(hz(n) * 2 ** (c / 1200), t + vib * .0009 * np.sin(2 * np.pi * 5.2 * t + i), i * .29 + n * .13)
    e = np.minimum(t / a, 1) * np.where(t > d, np.exp(-(t - d) / (r / 4)), 1); return [lp(x, cut) * e / (len(notes) * 1.4) for x in o]
def P(notes, t, d, g, cut=1100, a=.5, r=.7, vib=0., rv=.5): q = pad(notes, d, cut, a, r, vib); M(q[0], t, g, -.6, rv); M(q[1], t, g, .6, rv)
def choir(notes, t, d, g, a=.35):
    q = pad(notes, d, 6000, a, .9, 1.)
    for i, x in enumerate(q): M(bp(x, 560, 820) * 1.6 + bp(x, 1000, 1350) * 1.0 + bp(x, 2500, 3100) * .5 + lp(x, 350) * .5, t, g, (-.5, .5)[i], .9)
def brass(notes, t, d, g):
    q = tt(d + .3); e = np.minimum(q / .05, 1) * np.where(q > d, np.exp(-(q - d) / .08), 1)
    for n in notes: x = sum(saw(hz(n) * 2 ** (c / 1200), q, c * .1) for c in (-7, 0, 8)) / 3; w = np.exp(-q * 1.6); M((lp(x, 700) * (1 - w) + lp(x, 2600) * w) * e, t, g / len(notes) ** .6, 0, .5)
@functools.lru_cache(None)
def taiko(k=0): t = tt(1.1); f = (52, 74, 98)[k] * (1 + 1.1 * np.exp(-t * 26)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (5, 7, 9)[k]) + lp(noise(1.1), 900) * np.exp(-t * 32) * 1.4
@functools.lru_cache(None)
def kick(): t = tt(.4); f = 46 + 110 * np.exp(-t * 30); return np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8))
@functools.lru_cache(None)
def clap(): t = tt(.3); n = bp(noise(.3), 900, 4200); return n * (np.exp(-t * 26) + .6 * np.exp(-np.abs(t - .012) * 300)) * 1.4
@functools.lru_cache(None)
def hat(o=0): t = tt(.2); return hp(noise(.2), 7500) * np.exp(-t * (26 if o else 75))
def bass(n, d): t = tt(d); return np.tanh(1.5 * (np.sin(2 * np.pi * hz(n) * t) + .35 * lp(saw(hz(n), t), 500))) * np.minimum(t / .006, 1) * np.minimum((d - t) / .03, 1) * np.exp(-t * 1.2)
def braam(n, d=2.4): t = tt(d); x = sum(saw(hz(n + o) * 2 ** (c / 1200), t, c * .07) for o in (0, 12, 7) for c in (-14, 0, 13)); x = np.tanh(x * .45); w = np.exp(-t * 1.5); return (lp(x, 320) * (1 - w) + lp(x, 1500) * w) * np.minimum(t / .03, 1) * np.minimum((d - t) / .8, 1)
def boom(d=2.8, f0=30, f1=80): t = tt(d); return np.sin(2 * np.pi * np.cumsum(f0 + f1 * np.exp(-t * 9)) / SR) * np.exp(-t * 1.7) + lp(noise(d), 260) * np.exp(-t * 2.4) * 2.2
def crash(d=2.6): t = tt(d); return hp(noise(d), 3200) * np.exp(-t * 2.2) * np.minimum(t / .002, 1)
def riser(d, hi=5000): t = tt(d); u = t / d; n = noise(d); return (lp(n, 500) * (1 - u) + lp(n, hi) * u) * u ** 2.4 + .35 * np.sin(2 * np.pi * np.cumsum(90 + 420 * u ** 2) / SR) * u ** 2
def heart(): t = tt(.7); g = lambda q: np.sin(2 * np.pi * np.cumsum(44 + 30 * np.exp(-q * 30)) / SR) * np.exp(-q * 12); q = np.clip(t - .22, 0, None); return g(t) + .7 * g(q) * (t > .22)
# ---------------------------------------------------------------- score (D minor; motif D F A G . F E D)
CH = {'Dm': (38, (50, 57, 62, 65)), 'Bb': (34, (50, 58, 62, 65)), 'F': (41, (53, 57, 60, 65)), 'C': (36, (52, 55, 60, 67)), 'Gm': (31, (50, 55, 58, 62)), 'A': (33, (49, 57, 61, 64)), 'Eb': (39, (51, 55, 58, 63))}
def drive(t0, t1, bpm, chords, lv=1., drums=True, st=True, fun=False, beats=4):
    b = 60 / bpm; k = 0
    while t0 + k * b / 2 < t1 - .02:
        t = t0 + k * b / 2; root, tri = CH[chords[int(k // (beats * 2)) % len(chords)]]; q = k % 8
        if k % (beats * 2) == 0: P(tri, t, min(beats * b, t1 - t), .13 * lv, 1500, .08, .3)
        if q in (0, 3, 6): M(bass(root, b * .45), t, .30 * lv, 0, .05)
        if st: M(stac(tri[(0, 2, 1, 3, 2, 1, 3, 2)[q]] + 12, .5 + .5 * lv), t, .20 * lv, -.35 if k % 2 else .35)
        if fun: M(pizz(tri[(3, 1, 2, 0, 3, 2, 1, 2)[q]] + 12), t, .16 * lv, .4 if k % 2 else -.4)
        if drums:
            if q in (0, 5): M(kick(), t, .42 * lv, 0, .03)
            if q in (2, 6): M(clap(), t, .17 * lv, .1, .2)
            M(hat(q == 7), t, .055 * lv, .3, .05)
        k += 1
def war(t0, t1, bpm, chords, lv=1.):
    b = 60 / bpm; k = 0
    while t0 + k * b / 4 < t1 - .02:
        t = t0 + k * b / 4; root, tri = CH[chords[int(k // 16) % len(chords)]]; q = k % 16
        if q == 0: P(tri, t, min(4 * b, t1 - t), .14 * lv, 1700, .05, .3); brass((tri[0] - 12, tri[0]), t, min(1.7 * b, t1 - t), .17 * lv)
        if q in (0, 3, 6, 8, 11, 14): M(taiko(0 if q in (0, 8) else 1), t, .42 * lv, -.15 if q % 4 else .1, .25)
        if q in (12, 13, 15): M(taiko(2), t, .2 * lv, .35, .25)
        M(stac(tri[(0, 0, 2, 0, 3, 0, 2, 1, 0, 0, 2, 0, 3, 2, 1, 2)[q]], .6 + .4 * lv), t, .21 * lv, -.4 if k % 2 else .4)
        if q % 4 == 0: M(bass(root, b * .8), t, .26 * lv, 0, .05)
        k += 1
def tune(seq, t0, b, inst, g, oc=0, pan=0.):
    t = t0
    for n, d in seq:
        if n: M(inst(n + oc), t, g, pan, .6)
        t += d * b
# A. cold open: in the dark
def cold(t0, lv=1.):
    P((26, 38), t0, 1.75, .5 * lv, 260, .05, .2); [M(heart(), t0 + .05 + i * .58, .5 * lv) for i in range(3)]; P((74, 75), t0, 1.8, .055 * lv, 5000, .6, .15, 1.)
cold(0); M(riser(.85, 7000), 1.23, .24)
# B. the city and the three heroes
t = 2.08; M(boom(2.0), t, .34); M(crash(), t, .10); drive(t, 5.98, 126, ('Dm', 'Bb'), .8, fun=True); M(crash(), 6.62, .13); drive(6.0, 13.46, 126, ('Dm', 'F', 'Bb', 'C'), 1., fun=True); tune([(74, 1), (77, 1), (81, 1.5), (79, .5), (77, 1), (76, 1), (74, 2)], 7.71, 60 / 126, bell, .07)
[M(taiko(0), a, .5, 0, .3) for a in (13.5, 14.29)]; M(braam(26, 1.9), 14.29, .34, 0, .4); choir((62, 65, 69), 14.29, 1.3, .55); M(riser(.75), 13.55, .16)
# C. my turn ... nothing
[M(piano(n), 16.02 + i * .34, .15, (-.3, .3)[i % 2], .6) for i, n in enumerate((62, 65, 69, 65, 62, 65, 69, 74))]; P((50, 57, 62), 16.0, 2.6, .10, 800, 1.); M(riser(1.3, 7000), 17.42, .20); [M(taiko(2), 18.0 + i * .09, .08 + .02 * i, .2) for i in range(8)]
M(piano(38), 20.02, .22, 0, .8); M(piano(37), 20.85, .22, 0, .8); P((37, 44, 49), 21.54, 1.35, .16, 600, .5)
# D. the laugh: clumsy tuba and pizzicato, cut dead when one man is not laughing
b = 60 / 138
for i in range(9): M(bass((38, 45)[i % 2], .2), 23.06 + i * b, .34, 0, .1); M(pizz((62, 65, 68, 65)[i % 4] + 12), 23.06 + (i + .5) * b, .13, .3); M(pizz((57, 60, 62, 60)[i % 4] + 12), 23.06 + (i + .5) * b, .10, -.3)
# E. Wick: mystery, then the night street
P((38, 50, 57, 64), 27.08, 2.8, .17, 700, .8, .8); tune([(74, 1), (81, 1), (80, 1), (77, 1.5)], 27.96, .46, bell, .075, 0, .2); P((37, 49, 56, 63), 29.92, 2.1, .18, 700, .4, .4); [M(heart(), 29.95 + i * .72, .42) for i in range(3)]
P((26, 38), 32.1, 2.2, .35, 240, .3, .6); P((50, 57, 65), 33.0, 3.0, .10, 900, .9, .6); tune([(69, 1), (74, 1), (77, 1), (76, 3)], 34.3, .5, piano, .10, 0, -.2)
P((34, 46, 58, 62, 65), 36.67, 1.8, .15, 1100, .6, .5); P((31, 43, 55, 58, 62, 67), 38.42, 2.15, .24, 2000, .7, .2); choir((62, 67, 70), 38.42, 1.95, .5, .8); tune([(74, 1), (77, 1), (81, 1), (86, 2)], 38.5, .42, bell, .09); M(riser(1.5, 7000), 39.06, .26)
# F. the Shadow Games
t = 40.58; M(boom(), t, .55); M(crash(), t, .16); M(braam(26, 1.6), t, .32, 0, .4); war(t, 44.22, 138, ('Dm', 'Bb'), .85)
P((38, 50, 57, 62), 44.29, 1.7, .16, 420, .02, .2); [M(heart(), 44.33 + i * .6, .5) for i in range(3)]; M(pizz(74), 46.12, .16, 0, .8); M(pizz(77), 46.45, .16, 0, .8); M(pizz(81), 46.78, .18, 0, .8); M(riser(.9, 8000), 46.48, .22)
war(47.38, 52.12, 144, ('Dm', 'C', 'Bb', 'C'), 1.05); [M(crash(1.6), a, .13) for a in (47.38, 49.46, 51.55)]
t = 52.17; M(boom(), t, .6); M(crash(), t, .16); M(braam(27, 2.0), t, .36, 0, .5); choir((63, 66, 70, 75), t, 1.4, .8); [M(taiko(0), 53.75 + i * .47, .3, 0, .3) for i in range(8)]; P((39, 51, 58, 63), 53.75, 1.8, .14, 600, .3, .3); P((39, 51, 58, 64), 55.62, 1.5, .17, 800, .3, .3)
P((40, 52, 59, 64), 57.12, 1.5, .26, 2200, .3, .2); choir((64, 67, 71, 76), 57.12, 1.3, .8, .5); M(riser(1.5, 8000), 57.15, .30)
# G. the lights go out, one by one
for i, (a, bb, r) in enumerate(((58.67, 60.55, 38), (60.58, 61.5, 39), (61.5, 62.5, 40), (62.5, 64.56, 41))):
    d = bb - a; P((r, r + 12, r + 19, r + 24), a, d, .20, 1500 + 400 * i, .03, .1, 1.); k = 0
    while a + k * .104 < bb: M(stac(r + 24 + (0, 1)[k % 2], 1.), a + k * .104, .13 + .02 * i, .3 if k % 2 else -.3); k += 1
    k = 0
    while a + k * .416 < bb: M(taiko(k % 2), a + k * .416, .4, 0, .25); k += 1
P((42, 54, 61, 66), 64.58, .58, .24, 3200, .05, .02, 1.); M(riser(.6, 9000), 64.58, .30)
# H. black. then the shadow of a dragon, afraid
P((25, 37), 66.72, 5.3, .42, 220, 1.2, .4); [M(heart(), a, .55) for a in np.arange(67.0, 72.0, .62)]; P((73, 74), 67.6, 4.4, .05, 5000, 2.5, .2, 1.); P((49, 50), 69.67, 2.4, .11, 900, 1.0, .2, 1.); cold(72.12, 1.1); M(riser(1.9, 6000), 72.2, .20)
# I. too big to see
P((26, 38, 50), 74.21, 2.2, .26, 420, .3, .4); tune([(62, 1), (65, 1), (69, 1), (67, 1.6)], 74.5, .48, piano, .15); M(riser(.95, 8000), 76.18, .26)
t = 76.38 + .75; M(boom(3.6, 26, 90), t, .85); M(braam(26, 3.4), t, .46, 0, .5); M(crash(3.), t, .14); choir((50, 57, 62, 65, 69), t, 1.55, 1.1, .1); [M(taiko(0), t + a, .5, 0, .3) for a in (0, .83)]
t = 78.75; M(boom(2.6), t, .6); P((34, 46, 53, 58, 62), t, 1.15, .30, 2400, .05, .2); brass((58, 62, 65, 70), t, 1.1, .30); choir((58, 62, 65, 70), t, 1.05, 1.0, .1); t = 79.95; M(boom(3.), t, .75); M(braam(26, 1.4), t, .45, 0, .6); choir((62, 69, 74), t, 1.0, 1.0, .05); M(crash(), t, .12)
# ---------------------------------------------------------------- sound design
@functools.lru_cache(None)
def smp(n): x = dec(os.path.join(ROOT, 'assets', 'sfx_cc0', n + '.ogg')); return x / (np.abs(x).max() + 1e-9)
def F(n, t, g=1., rate=1., pan=0., rv=.15, a=0., d=None, lo=None):    # a recording: rate < 1 = lower and slower
    x = smp(n)[int(a * SR):]; x = x[:int(d * rate * SR)] if d else x
    if rate != 1: x = np.interp(np.arange(0, len(x) - 1, rate), np.arange(len(x)), x)
    if lo: x = lp(x, lo)
    n_ = len(x); f = min(n_ // 4, int(.03 * SR)); x = x.copy(); x[-f:] *= np.linspace(1, 0, f)
    if a: x[:f] *= np.linspace(0, 1, f)
    X(x, t, g, pan, rv)
def whoosh(t, d=.45, g=.3, lo=400, hi=4000, sweep=1): u = tt(d) / d; x = bp(noise(d), lo, hi) * np.sin(np.pi * u ** (1 + .6 * sweep)) ** 2; i = int(t * SR); p = np.linspace(-.7, .7, len(x)); FX.b[0, i:i + len(x)] += x * g * np.cos((p + 1) * np.pi / 4) * 1.4; FX.b[1, i:i + len(x)] += x * g * np.sin((p + 1) * np.pi / 4) * 1.4
def impact(t, g=1.): X(boom(1.6, 34, 120), t, .55 * g, 0, .1); F('hit_05', t, .5 * g, .5); F('rock_breaking_01', t, .6 * g, .7, 0, .3); X(crash(.9), t, .10 * g)
def bed(n, t0, t1, g, rate=1., a=0., f0=.15, f1=.25, lo=None):
    x = np.tile(smp(n), 6); x = np.interp(np.arange(int(a * SR), int(a * SR) + (t1 - t0) * SR * rate, rate), np.arange(len(x)), x); x = lp(x, lo) if lo else x; q = np.arange(len(x)) / SR; e = np.minimum(q / f0, 1) * np.minimum(np.maximum((t1 - t0) - q, 0) / f1, 1)
    FX.add(x * e, t0, g, -.4); FX.add(np.roll(x, SR * 3) * e, t0, g, .4); FR.add(x * e, t0, g * .2)
def cheer(t, d=1.4, g=.3): bed('crowd', t, t + d, g, 1.12, rng.uniform(0, 12), .06, .5); bed('applause', t, t + d, g * .8, 1., 2 + rng.uniform(0, 4), .1, .5)
def laughs(t0, t1, g):
    for i in range(26):
        n, a, d = (('giggle', .2, 2.0), ('giggle', 3.2, 1.9), ('laughter', 1.6, 1.3), ('laughter', 7.0, 1.4), ('laughter', 0., 1.2))[i % 5]; t = t0 + rng.uniform(0, max(.1, t1 - t0 - .9)); F(n, t, g * rng.uniform(.4, 1.), rng.uniform(.72, 1.25), rng.uniform(-.8, .8), .35, a, min(d, t1 - t))
def dark(t, d=.9, g=.3): u = tt(d) / d; X(lp(noise(d), 700) * np.sin(np.pi * u) * (1 + .6 * np.sin(2 * np.pi * 13 * u * d)) + .4 * np.sin(2 * np.pi * np.cumsum(70 + 50 * u) / SR) * np.sin(np.pi * u), t, g, 0, .4)      # shadow moving
def step(t, g=.2, pan=0.): X(lp(noise(.12), 1400) * np.exp(-tt(.12) * 45) * 2 + np.sin(2 * np.pi * 85 * tt(.12)) * np.exp(-tt(.12) * 40), t, g, pan, .15)
def clunk(t, g=.5): F('metal_hit_01', t, g, .45, 0, .5); X(np.sin(2 * np.pi * 58 * tt(.5)) * np.exp(-tt(.5) * 9), t, g * .8)
def buzz(t, d, g=.06): q = tt(d); X(lp(np.sign(np.sin(2 * np.pi * 100 * q)), 1800) * (.6 + .4 * (rng.random(len(q) // 1200 + 1) > .35).repeat(1200)[:len(q)]), t, g)
def night(t0, t1, g=.05): bed('crickets', t0, t1, g, 1., 0, .3, .3)
bed('crowd', 0, 1.9, .10, .9, 4, .02, .2, 1800); F('dragon_roar', 1.21, .55, .55, 0, .4, .2, 1.1, 900); F('metal_hit_01', 0.0, .3, .6, .4)
whoosh(2.02, .7, .35); night(2.1, 5.9, .02); dark(3.8, 1.0, .5); F('snarls', 4.85, .28, .8, .2, .3, .2, .55); F('wolf', 4.72, .55, 1.15, .2, .45); whoosh(5.95, .7, .3); F('snarl_attack', 6.02, .4, .9, -.4, .2, 13.6, .6); F('bear_1', 6.05, .5, .8, .4); impact(6.62, 1.); cheer(6.6, 1.1, .16); F('dog_growl', 7.8, .5, .7, .2, .2)
# train: engine, rail clatter and a two-tone horn; gallop on top
bed('engine', 8.76, 10.17, .30, 1.35, 1, .08, .08); [X(np.tanh(sum(saw(hz(n), tt(.75)) for n in (62, 65, 69, 74)) * .4) * np.minimum(tt(.75) / .03, 1) * np.minimum((.75 - tt(.75)) / .2, 1), 9.0, .10, .3, .4)]; [(step(8.8 + i * .125, .30, -.3)) for i in range(11)]; whoosh(8.8, 1.3, .22, 300, 2500)
F('bear_2', 10.22, .6, .72, -.2, .35); F('cave_in', 11.5, .40, 1.1, 0, .3, 0, 2.0); impact(11.84, .7); F('bear_1', 12.0, .40, .62, 0, .3); F('rock_falling_01', 12.5, .7, .8, .3, .3); F('rock_falling_03', 12.8, .7, .7, -.3, .3); F('rock_breaking_01', 13.0, .6, .8)
whoosh(13.48, .35, .22); F('dragon_roar', 14.86, .75, .92, 0, .45, .05, 1.2); [whoosh(14.4 + i * .5, .4, .22, 120, 900) for i in range(3)]; cheer(14.5, 1.4, .10)
bed('crowd', 16., 18.7, .035, .9, 8, .3, .1, 1500); [step(17.45 + i * .36, .30) for i in range(4)]; clunk(17.42, .5); clunk(18.66, .35); buzz(17.45, 1.2, .02); F('cough_01', 19.2, .12, 1., .5, .7); F('dog_growl', 20.05, .55, .6, -.3, .3); F('bear_2', 20.9, .30, .6, .3, .3, 0, .6); whoosh(21.5, .8, .2, 200, 1500)
laughs(23.0, 27.02, .30); bed('crowd', 23.0, 27.03, .06, 1.2, 14, .1, .03); [F('giggle', 26.02, .4, r, p, .2, .2, .7) for r, p in ((1.15, -.4), (.8, .4))]
night(27.96, 29.9, .03); whoosh(28.25, .5, .16, 800, 6000); X(bell(93), 28.32, .10, .3, .7); X(bell(98), 28.40, .07, .3, .7); F('breath', 30.3, .15, .9)
F('metal_falling_01', 32.02, .7, .9, -.1, .3); F('glass', 32.04, .85, .9, 0, .4); F('glass_falling_02', 32.3, .5, 1., .2, .4); step(32.04, .5)
night(33.0, 40.4, .07); whoosh(33.0, .22, .25, 300, 2500); step(33.12, .5, -.2); buzz(34.3, 1.6, .012); whoosh(38.4, 1.7, .26, 200, 2500); F('howl', 39.2, .14, .7, .5, .8, 0, None, 1500)
cheer(40.55, 3.2, .26); bed('crowd', 40.6, 44.25, .10, 1.05, 3, .1, .1); F('ooo', 40.8, .25, 1.1, -.3, .5); whoosh(42.3, .7, .25); F('dog_growl', 42.5, .4, .8, -.3); dark(42.6, .8, .6); impact(43.0, .6); F('snarl_attack', 43.02, .45, .8, .2, .2, 15.6, .7); F('bear_1', 43.2, .35, .7, .3, .3)
[X(bell(n), 44.3 + i * .04, .05, (-.5, .5)[i % 2], .8) for i, n in enumerate((98, 101, 105, 110))]; X(hp(noise(.9), 5000) * np.exp(-tt(.9) * 5), 44.29, .10, 0, .6); F('breath', 45.0, .22, 1.2)
bed('crowd', 46.1, 52.1, .10, 1.05, 9, .2, .1); F('snarl_attack', 47.36, .7, .85, -.2, .25, 10.0, .8); whoosh(47.55, .6, .35); whoosh(48.32, .35, .4, 500, 6000); F('swish_3', 48.34, .5, .35); F('cute_05', 48.75, .30, .62, .3, .3); whoosh(49.12, .4, .35); F('howl', 49.2, .35, 1., .3, .3); impact(49.46, 1.05); F('metal_falling_03', 49.5, .5, .6, .4, .4); cheer(49.5, 1.0, .26); F('ooo', 49.6, .3, 1.2, .3, .4)
F('bear_2', 49.98, .7, .75, 0, .3); impact(50.46, 1.2); F('cave_in', 50.46, .4, 1.3, 0, .2, .2, .8); whoosh(50.75, .3, .35, 500, 5000); F('swish_7', 50.78, .5, .35); whoosh(51.22, .35, .35); F('bear_1', 51.22, .5, .95, .3, .3); impact(51.55, 1.15); F('metal_falling_03', 51.6, .5, .5, .4, .4); cheer(51.6, 1.0, .30)
F('dragon_roar', 52.2, .6, .8, 0, .5, .1, 1.3); bed('crowd', 52.1, 58.6, .055, 1., 17, .2, .2, 2500); F('snarls', 54.4, .10, .5, 0, .4, 3, 1.2); [whoosh(57.12 + i * .5, .5, .38, 100, 900) for i in range(3)]; F('dragon_roar', 57.2, .55, 1.05, 0, .45, .05, 1.3)
buzz(58.7, .58, .03)
for a, g in ((59.29, 1.), (60.94, 1.)): impact(a, 1.1 * g); F('glass', a, .9, .75, -.2, .35); F('glass_breaking_03', a + .02, .7, .9, .3, .3); F('glass_falling_02', a + .22, .6, .85, .2, .4); buzz(a, .25, .12); clunk(a + .06, .5); F('ooo', a + .15, .45, 1.15, -.3, .5); F('metal_falling_01', a + .35, .4, .6, .3, .4)
bed('crowd', 59.4, 65.1, .15, 1.25, 6, .3, .05); F('dragon_roar', 59.6, .4, 1.1, .3, .4, 0, .9); F('dragon_roar', 61.1, .35, 1.2, -.3, .4, 0, .9); [step(62.5 + i * .24, .34, (-.2, .2)[i % 2]) for i in range(9)]; clunk(62.52, .5); clunk(63.5, .5); buzz(64.58, .6, .07)
F('metal_hit_01', 65.18, .9, .35, 0, .8); X(np.sin(2 * np.pi * np.cumsum(180 * np.exp(-tt(.5) * 7) + 28) / SR) * np.exp(-tt(.5) * 6), 65.18, .7, 0, .5)
F('breath', 66.2, .22, .9, 0, .5); dark(66.75, .7, .3); [step(67.5 + i * .09, .10, .4) for i in range(6)]; F('cute_05', 68.0, .30, .8, .35, .4); F('cute_01', 68.75, .38, .72, .3, .4); F('cute_05', 69.2, .25, .7, .3, .4); F('breath', 69.72, .25, 1.1, 0, .2)
X(lp(noise(9.), 130) * np.minimum(tt(9.) / 4, 1) * np.minimum((9. - tt(9.)) / .3, 1) * 3, 69.7, .16); [step(70.98 + i * .38, .28) for i in range(3)]; F('dragon_roar', 73.0, .5, .42, 0, .5, .1, 1.1, 700)
F('dragon_roar', 77.08, .95, .5, 0, .5, .05, 1.9, 1600); whoosh(77.0, .6, .5, 120, 1500); F('ooo', 78.8, .35, .9, -.3, .7); F('ooo', 78.95, .30, 1.1, .3, .7); whoosh(78.7, .9, .35, 150, 2000); whoosh(79.62, .3, .35, 100, 900)
# ---------------------------------------------------------------- mix: voice first, music and effects make room
v = dec(os.path.join(B, 'voice_cut.wav'))[:N]; v = np.pad(v, (0, N - len(v))); v = v / np.abs(v).max() * .72; vr = np.sqrt(np.mean(v[np.abs(v) > .02] ** 2))
def verb(b, d, wet):
    q = tt(d); o = np.zeros((2, N))
    for c in range(2): ir = lp(rng.standard_normal(len(q)), 6500) * np.exp(-q / (d / 4.5)); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum()); o[c] = fftconvolve(b[c], ir)[:N] * wet
    return o
mus = MU.b[:, :N] + verb(RV.b, 2.6, .9); fx = FX.b[:, :N] + verb(FR.b, 1.9, .9); en = np.sqrt(sosfilt(butter(1, 8 / (SR / 2), output='sos'), v ** 2).clip(0)); duck = np.clip(en / (vr * .5), 0, 1)
r = np.exp(-1 / (.22 * SR)); z = 0.; dk = duck.copy()
for i in range(0, N, 48): z = max(duck[i], z * r ** 48); dk[i:i + 48] = z
dk = lp(dk, 14, 1).clip(0, 1); mr = lambda x: np.sqrt(np.mean(x ** 2)); mus *= vr / mr(mus) * 10 ** (float(os.environ.get('MUS', -7.5)) / 20); fx *= vr / mr(fx) * 10 ** (float(os.environ.get('FXG', -8.0)) / 20)
dry = np.zeros(N); ev = lambda a, b_: slice(int(a * SR), int(b_ * SR)); vv = np.vstack([v, v]); sh = np.zeros(N)
for a, b_ in ((S_(0) - .05, E_(0) + .05), (S_(45) - .05, E_(45) + .05), (S_(40) - .02, E_(40) + .1)): sh[ev(a, b_)] = v[ev(a, b_)]
vv = vv + verb(np.vstack([sh, sh]), 1.6, .35)          # shouts ring across the arena
mix = vv + mus * (1 - .52 * dk) + fx * (1 - .45 * dk)
hush = np.ones(N); hush[ev(65.75, 66.7)] = .12; hush = lp(np.concatenate([hush[::-1], hush])[::-1][:N] if False else hush, 6, 1); mix *= hush.clip(.1, 1)     # near silence after the last light
q = int(.35 * SR); mix[:, -q:] *= np.linspace(1, 0, q) ** .8; mix /= np.abs(mix).max()
def save(p, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', p], input=x.astype(np.float32).T.copy().tobytes(), check=True)
pre = os.path.join(B, 'premaster.wav'); out = os.path.join(B, 'mix.wav'); save(pre, mix * .5); save(os.path.join(B, 'music_stem.wav'), mus * .5); g = 0.
for it in range(6):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f'acompressor=threshold=-20dB:ratio=2.2:attack=10:release=160,volume={g:.2f}dB,alimiter=limit=0.72:attack=3:release=90:level=false,aresample=48000', '-c:a', 'pcm_s24le', out], check=True)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]); print(f'master pass {it}: {I:.1f} LUFS, peak {tp:.1f} dBFS', flush=True)
    if abs(I + 10) < .3: break
    g += (-10 - I) * 1.1
# balance report per story part: voice level over music + effects
for n, a, b_ in (('cold', 0, 1.9), ('heroes', 2.1, 15.9), ('nothing', 16, 22.9), ('laugh', 23.1, 27), ('wick', 27.1, 40.4), ('games', 40.6, 52), ('final', 52.2, 58.6), ('lights', 58.7, 65.2), ('silence', 65.8, 66.6), ('dark', 66.9, 74), ('reveal', 74.3, 78.7), ('wide', 78.8, 81)):
    s = ev(a, b_); m = np.abs(v[s]) > .02; bg = (mus * (1 - .52 * dk) + fx * (1 - .45 * dk))[:, s].mean(0); db = lambda x: 20 * np.log10(mr(x) + 1e-6); print(f'{n:8s} mix {db(mix[:, s]):6.1f} dB   voice over background {db(v[s][m]) - db(bg[m]) if m.sum() > 999 else 0:5.1f} dB   music {db(mus[:, s]):6.1f}  fx {db(fx[:, s]):6.1f}')
