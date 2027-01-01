# lost_sound: the sound world of LOST AND FOUND, on top of race_sound: a small waltz for a music box, shelves, paper labels, a counter bell, a night train, a song in a bottle.
from race_sound import *; import race_sound as _r
globals().update({k: v for k, v in vars(_r).items() if not k.startswith('__')})
CH.update({'Fw': (41, (53, 57, 60, 65)), 'Dw': (38, (53, 57, 62, 65)), 'Bw': (34, (53, 58, 62, 65)), 'Cw': (36, (52, 55, 60, 64)), 'C7': (36, (52, 58, 60, 64)), 'Gw': (31, (55, 58, 62, 67)), 'Aw': (33, (52, 57, 61, 64)), 'Bbm': (34, (53, 58, 61, 65))})
LULL = ((72, 1), (69, 2), (70, 1), (67, 2), (69, 1), (65, 2), (67, 1), (64, 2), (72, 1), (69, 2), (74, 1), (70, 2), (69, 1), (67, 2), (65, 3))      # the song: its second half is missing until Part 3
T = lambda i: W(i) - .05
def box_(n): return bell(n)      # the music box plays bells, very short
def waltz(t0, t1, bpm, chords, lv=1., tune_=None, oc=0, light=False):
    """3/4: bass on one, two soft plucks, and a music box that walks over the chord"""
    b = 60 / bpm; k = 0
    while t0 + k * b < t1 - .05:
        t = t0 + k * b; root, tri = CH[chords[(k // 3) % len(chords)]]; q = k % 3
        if q == 0: M(pizz(root + 12), t, .34 * lv, 0, .2); P(tri, t, min(3 * b, t1 - t), .085 * lv, 1300, .12, .4)
        else: [M(pizz(n), t, .15 * lv, p, .3) for n, p in ((tri[1], -.3), (tri[2], .3))]
        if not light: M(bell(tri[(0, 2, 3)[q]] + 12), t + b / 2, .055 * lv, .4 if k % 2 else -.4, .9)
        k += 1
    if tune_: tune([x for x in LULL[:tune_]], t0, b, bell, .13 * lv, oc)
def lull(t, b=.36, inst=bell, g=.13, n=8, oc=0, a=0): tune(LULL[a:a + n], t, b, inst, g, oc)
def ding(t, g=.28): M(bell(88), t, g, .1, .8); M(bell(100), t, g * .3, .1, .8); X(hp(noise(.01), 3000) * np.exp(-tt(.01) * 400), t, .1)
def paper(t, d=.18, g=.16): q = tt(d); X(bp(noise(d), 1500, 8000) * (rng.random(len(q) // 300 + 1) > .45).repeat(300)[:len(q)] * np.sin(np.pi * q / d), t, g, 0, .1)
def tack(t, g=.35): X(np.sin(2 * np.pi * 210 * tt(.1)) * np.exp(-tt(.1) * 45) + lp(noise(.1), 1800) * np.exp(-tt(.1) * 60), t, g, 0, .1)
def ticks(t0, t1, g=.08, b=.5):
    k = 0
    while t0 + k * b < t1: X(np.sin(2 * np.pi * (1900, 1500)[k % 2] * tt(.03)) * np.exp(-tt(.03) * 160) + bp(noise(.03), 2500, 7000) * np.exp(-tt(.03) * 220), t0 + k * b, g, (-.2, .2)[k % 2], .3); k += 1
def train_(t0, d, g=.2, stop=False, rate=6.):      # a small steam train: puffs, wheels on joints, a far whistle
    k = 0.; q = tt(d); X(lp(noise(d), 220) * np.minimum(q / .3, 1) * np.minimum((d - q) / .3, 1) * 2, t0, g * .5, 0, .2); t = 0.
    while t < d: u = t / d; r = rate * (1 - .75 * u) if stop else rate; X(bp(noise(.16), 500, 3800) * np.exp(-tt(.16) * (16 if int(k) % 4 else 11)), t0 + t, g * (1. if int(k) % 4 == 0 else .55) * (1 - .5 * u if stop else 1), 0, .25); int(k) % 2 == 0 and [X(np.sin(2 * np.pi * 120 * tt(.06)) * np.exp(-tt(.06) * 60), t0 + t + z, g * .7, .2, .1) for z in (0, .07)]; t += 1 / r; k += 1
def whistle_(t, d=.9, g=.12): q = tt(d); e = np.minimum(q / .06, 1) * np.minimum((d - q) / .2, 1); X(sum(np.sin(2 * np.pi * f * (1 - .05 * np.exp(-q * 12)) * q) for f in (523, 622, 784)) / 3 * e + bp(noise(d), 1500, 5000) * e * .10, t, g, .2, .9)
def drawer(t, d=.4, g=.14): q = tt(d); X(lp(noise(d), 900) * np.sin(np.pi * q / d) ** .5 * (1 + .5 * np.sin(2 * np.pi * 38 * q)), t, g, 0, .1); tack(t + d, g * 2)
def cork(t, g=.4): pop(t, g); X(np.sin(2 * np.pi * np.cumsum(300 + 500 * tt(.09) / .09) / SR) * np.exp(-tt(.09) * 20), t, g * .8, 0, .2)
def tear(t, g=.10, n=76): M(bell(n), t, g, 0, 1.)
def deep(t, d, root=38, g=.16): P((root, root + 12, root + 15, root + 19), t, d, g, 620, .5, .6)
def knock(t, n=2, g=.4, dt=.2): [X(np.sin(2 * np.pi * 180 * tt(.12)) * np.exp(-tt(.12) * 34) + lp(noise(.12), 1100) * np.exp(-tt(.12) * 50), t + i * dt, g, 0, .15) for i in range(n)]
def glasshit(t, g=.3): X(np.sin(2 * np.pi * 320 * tt(.2)) * np.exp(-tt(.2) * 26) + lp(noise(.2), 900) * np.exp(-tt(.2) * 40), t, g, 0, .15); X(np.sin(2 * np.pi * 2300 * tt(.3)) * np.exp(-tt(.3) * 18), t, g * .12, 0, .3)
