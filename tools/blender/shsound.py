# shsound: instruments, sound effects and mastering for the Film by Rocky story films (Parts 2 and 3; Part 1 keeps its own copy in shmix.py).
# EP=2 -> build/shadow2; SER=nine EP=1 -> build/nine1. Use: from shsound import *; write the score with M/P/choir/drive..., effects with F/X/impact..., then master(shouts, quiet, parts).
import os, sys, json, subprocess, re, functools
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); EP = int(os.environ.get('EP', 2)); B = os.path.join(ROOT, 'build', '%s%d' % (os.environ.get('SER', 'shadow'), EP)); SR = 48000; rng = np.random.default_rng(12)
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
def cold(t0, lv=1.):
    P((26, 38), t0, 1.75, .5 * lv, 260, .05, .2); [M(heart(), t0 + .05 + i * .58, .5 * lv) for i in range(3)]; P((74, 75), t0, 1.8, .055 * lv, 5000, .6, .15, 1.)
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
def master(shouts=(), quiet=(), parts=()):
    """voice first, music and effects make room; quiet = (start, end, level) near-silences"""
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
    for a, b_ in shouts: sh[ev(a, b_)] = v[ev(a, b_)]
    vv = vv + verb(np.vstack([sh, sh]), 1.6, .35)          # shouts ring across the arena
    mix = vv + mus * (1 - .52 * dk) + fx * (1 - .45 * dk)
    hush = np.ones(N)
    for a, b_, k in quiet: hush[ev(a, b_)] = k
    hush = lp(hush, 6, 1); mix *= hush.clip(.03, 1)
    q = int(.35 * SR); mix[:, -q:] *= np.linspace(1, 0, q) ** .8; mix /= np.abs(mix).max()
    def save(p, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', p], input=x.astype(np.float32).T.copy().tobytes(), check=True)
    pre = os.path.join(B, 'premaster.wav'); out = os.path.join(B, 'mix.wav'); save(pre, mix * .5); save(os.path.join(B, 'music_stem.wav'), mus * .5); g = 0.
    for it in range(6):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f'acompressor=threshold=-20dB:ratio=2.2:attack=10:release=160,volume={g:.2f}dB,aresample=192000,alimiter=limit=0.74:attack=3:release=90:level=false,aresample=48000', '-c:a', 'pcm_s24le', out], check=True)
        e = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]); print(f'master pass {it}: {I:.1f} LUFS, peak {tp:.1f} dBFS', flush=True)
        if abs(I + 10) < .3: break
        g += (-10 - I) * 1.1
    for n, a, b_ in parts:
        s = ev(a, b_); m = np.abs(v[s]) > .02; bg = (mus * (1 - .52 * dk) + fx * (1 - .45 * dk))[:, s].mean(0); db = lambda x: 20 * np.log10(mr(x) + 1e-6); print(f'{n:8s} mix {db(mix[:, s]):6.1f} dB   voice over background {db(v[s][m]) - db(bg[m]) if m.sum() > 999 else 0:5.1f} dB   music {db(mus[:, s]):6.1f}  fx {db(fx[:, s]):6.1f}')
