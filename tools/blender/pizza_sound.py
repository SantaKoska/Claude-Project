# pizza_sound: the sound world of IF I'M LATE, I'M THE PIZZA, on top of race_sound: a tarantella with a mandolin, a tuba for the monsters, a scooter, a timer, a stomach.
from race_sound import *; import race_sound as _r
globals().update({k: v for k, v in vars(_r).items() if not k.startswith('__')})
CH.update({'am': (33, (57, 60, 64, 69)), 'dm': (38, (57, 62, 65, 69)), 'E7': (28, (56, 59, 62, 68)), 'Cm_': (36, (55, 60, 64, 67)), 'G_': (31, (55, 59, 62, 67)), 'F_': (29, (53, 57, 60, 65)), 'Am_': (33, (57, 61, 64, 69))})
TAR = ((69, 1), (71, 1), (72, 1), (71, 1), (69, 1), (68, 1), (69, 2), (64, 1), (69, 3), (72, 1), (74, 1), (76, 1), (74, 1), (72, 1), (71, 1), (72, 2), (69, 1), (72, 3), (76, 2), (77, 1), (76, 2), (74, 1), (74, 2), (76, 1), (74, 2), (72, 1), (72, 1), (71, 1), (69, 1), (71, 1), (69, 1), (68, 1), (69, 3))      # the family tune, in eighths
T = lambda i: W(i) - .05
@functools.lru_cache(None)
def mand(n):      # a mandolin: two strings, very short
    t = tt(.6); f = hz(n); return sum(np.sin(2 * np.pi * f * d * r * t + .3 * r) * np.exp(-t * (7 + 4 * r)) / r ** 1.1 for r in range(1, 7) for d in (1., 1.004)) * .5 * np.minimum(t / .001, 1)
def tuba(n, t, d=.3, g=.4): q = tt(d + .1); x = np.tanh(1.4 * (np.sin(2 * np.pi * hz(n) * q) + .5 * lp(saw(hz(n), q), 420))) * np.minimum(q / .02, 1) * np.where(q > d, np.exp(-(q - d) / .03), 1); M(x, t, g, 0, .1)
def taran(t0, t1, bpm, chords, lv=1., drums=True, mel=True, oc=0, k0=0):
    """6/8: bpm counts the two big beats of a bar"""
    e = 60 / bpm / 3; k = k0
    while t0 + (k - k0) * e < t1 - .03:
        t = t0 + (k - k0) * e; root, tri = CH[chords[(k // 6) % len(chords)]]; q = k % 6
        if q in (0, 3): tuba(root + (12 if root < 30 else 0) + (0 if q == 0 else 7), t, e * 1.5, .22 * lv)
        elif q in (2, 5): [M(pizz(n), t, .10 * lv, p, .2) for n, p in ((tri[1], -.3), (tri[2], .2), (tri[3], .3))]
        if drums: M(hat(q in (2, 5)), t, (.09 if q in (0, 3) else .05) * lv, .35, .05); q in (0,) and M(kick(), t, .32 * lv, 0, .03); q == 3 and M(clap(), t, .13 * lv, .1, .2)
        k += 1
    if mel: tarm(t0, e, .17 * lv, oc, t1)
def tarm(t, e, g=.16, oc=0, t1=99., a=0, n=99):
    for p, d in TAR[a:a + n]:
        if t >= t1 - .05: break
        M(mand(p + oc), t, g, -.15, .35); [M(mand(p + oc), t + e * i, g * .55, .15, .3) for i in range(1, d) if t + e * i < t1]; t += d * e
def moped(t0, d, g=.10, f0=70, f1=110, sweep=True):      # the scooter
    q = tt(d); f = (f0 + (f1 - f0) * np.minimum(q / .5, 1)) * (1 + .03 * np.sin(2 * np.pi * 3 * q)); x = lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.7 + .3 * np.sin(2 * np.pi * np.cumsum(f / 2) / SR)), 900) * np.minimum(q / .05, 1) * np.minimum((d - q) / .12, 1); X(x, t0, g, -.2, .1); sweep and whoosh(t0 + d * .4, min(.6, d * .5), g * 1.6, 300, 1800)
def bip(t, n=88, g=.14, d=.07): q = tt(d); X(np.sin(2 * np.pi * hz(n) * q) * np.minimum(q / .003, 1) * np.minimum((d - q) / .01, 1), t, g, 0, .1)
def countd(t0, t1, b=.5, g=.12):
    k = 0
    while t0 + k * b < t1: bip(t0 + k * b, 88 if k % 2 == 0 else 83, g); k += 1
def grow(t, d=.9, g=.35, rate=.8): F(('monster_5', 'monster_1', 'monster_9')[int(t * 7) % 3], t, g, rate, 0, .35, 0, d)
def lava(t0, d, g=.16): q = tt(d); X(lp(noise(d), 300) * np.minimum(q / .05, 1) * np.minimum((d - q) / .1, 1) * 2, t0, g, 0, .2); [pop(t0 + rng.uniform(0, d), g * .6) for _ in range(int(d * 5))]
def bubbles(t0, d, g=.12): [X(np.sin(2 * np.pi * np.cumsum(rng.uniform(260, 700) * (1 + 1.5 * tt(.13) / .13)) / SR) * np.sin(np.pi * tt(.13) / .13), t0 + rng.uniform(0, d), g * rng.uniform(.4, 1.1), rng.uniform(-.5, .5), .3) for _ in range(int(d * 12))]; q = tt(d); X(lp(noise(d), 500) * np.sin(np.pi * q / d), t0, g * .8, 0, .2)
def gulp_(t, g=.6): q = tt(.5); X(np.sin(2 * np.pi * np.cumsum(190 * np.exp(-q * 5) + 45) / SR) * np.exp(-q * 5) * np.minimum(q / .01, 1), t, g, 0, .3); q = tt(.16); X(np.sin(2 * np.pi * np.cumsum(120 + 900 * q / .16) / SR) * np.sin(np.pi * q / .16), t + .34, g * .5, 0, .3)
def burp_(t, d=1.3, g=.6): q = tt(d); u = q / d; f = 62 + 26 * np.sin(np.pi * u) + 9 * np.sin(2 * np.pi * 13 * q); x = np.tanh(2.2 * lp(saw(1, np.cumsum(f) / SR), 700 + 500 * 0)) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 21 * q))) * np.minimum(q / .04, 1) * np.minimum((d - q) / .25, 1); X(x, t, g, 0, .4); X(lp(noise(d), 500) * np.sin(np.pi * u), t, g * .8, 0, .3)
def belly(t0, d, g=.10): q = tt(d); X(lp(noise(d), 140) * (.6 + .4 * np.sin(2 * np.pi * .9 * q)) * np.minimum(q / .3, 1) * np.minimum((d - q) / .3, 1) * 4, t0, g, 0, .4); [X(np.sin(2 * np.pi * np.cumsum(70 + 40 * np.sin(2 * np.pi * 6 * tt(.4))) / SR) * np.sin(np.pi * tt(.4) / .4), t0 + a, g * 1.6, 0, .4) for a in np.arange(.5, d - .4, 1.7)]
def stampf(t, g=.7): M(taiko(0), t, g); M(taiko(0), t + .01, g * .6); X(boom(1.0, 32, 60), t, g * .5)
def door_bell(t, g=.26): M(bell(81), t, g, .1, .6); M(bell(77), t + .32, g, .1, .6)
def honk(t, g=.18, d=.22): q = tt(d); X(lp(np.sign(np.sin(2 * np.pi * 330 * q)) + np.sign(np.sin(2 * np.pi * 415 * q)), 2200) * np.minimum(q / .01, 1) * np.minimum((d - q) / .03, 1) * .5, t, g, .1, .2)
def splat(t, g=.4): X(lp(noise(.22), 1100) * np.exp(-tt(.22) * 18) * 2, t, g, 0, .1); X(bp(noise(.1), 800, 3000) * np.exp(-tt(.1) * 40), t + .02, g * .5)
def low(t, d, root=33, g=.16): P((root, root + 12, root + 15, root + 19), t, d, g, 620, .4, .5)
