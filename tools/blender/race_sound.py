# race_sound: the sound world of THE HUNDRED-YEAR RACE, on top of button_sound: a galloping score in G, running feet, a torch, a pencil that draws the world and a white that swallows it.
from button_sound import *; import button_sound as _b
globals().update({k: v for k, v in vars(_b).items() if not k.startswith('__')})
CH.update({'Gr': (31, (55, 59, 62, 67)), 'D': (38, (54, 57, 62, 66)), 'Emr': (28, (55, 59, 64, 67)), 'Cr': (36, (55, 60, 64, 67)), 'Bm': (35, (54, 59, 62, 66)), 'Amr': (33, (57, 60, 64, 69)), 'B7': (35, (54, 57, 59, 63))})
RACE = ((67, 1), (69, .5), (71, 1.5), (74, 1), (76, 1), (74, .5), (71, 1.5), (69, 1), (67, 1), (69, .5), (71, 1.5), (72, 1), (71, 1), (69, 2))      # the family's tune; it never reaches its last note (67) before Part 3 sits down
W = lambda i, k=0: L[i]['words'][k][1]
def race(t, b, inst=bell, g=.12, oc=0, n=99, pan=0.): tune(RACE[:n], t, b, inst, g, oc, pan)
pn = lambda seq, g=.17, rv=1.: [M(piano(n), a, g, 0, rv) for n, a in seq]
def feet(t0, t1, rate=5.6, g=.10, lo=1400):      # running
    k = 0
    while t0 + k / rate < t1: X(lp(noise(.08), lo) * np.exp(-tt(.08) * 52) * 2 + np.sin(2 * np.pi * 95 * tt(.08)) * np.exp(-tt(.08) * 50), t0 + k / rate + .006 * (k % 3), g * (1, .8)[k % 2], (-.2, .2)[k % 2], .08); k += 1
def fire(t0, d, g=.05):      # the torch
    q = tt(d); X(lp(noise(d), 420) * (.7 + .3 * np.sin(2 * np.pi * 5.1 * q)) * np.minimum(q / .05, 1) * np.minimum((d - q) / .08, 1) * 2, t0, g, .2, .05); [X(hp(noise(.012), 2500) * np.exp(-tt(.012) * 300), t0 + rng.uniform(0, d), g * rng.uniform(.4, 1.3), rng.uniform(-.3, .3), .05) for _ in range(int(d * 14))]
def scribble(t, d, g=.10, rate=13):      # a pencil that draws
    q = tt(d); a = np.abs(np.sin(np.pi * rate * q)) ** .6; X(bp(noise(d), 1800, 6500) * a * np.minimum(q / .03, 1) * np.minimum((d - q) / .06, 1), t, g, .1, .1); X(bp(noise(d), 500, 1300) * a * .5 * np.minimum((d - q) / .06, 1), t, g, -.1, .1)
def erase(t, d, g=.14):      # a world that turns into paper: everything gets thin, then silent
    q = tt(d); u = q / d; X(hp(noise(d), 3000) * np.sin(np.pi * u) ** 1.5 * (1 - .5 * u), t, g * .6, 0, .4); X(np.sin(2 * np.pi * np.cumsum(900 * (1 - .7 * u)) / SR) * np.sin(np.pi * u) ** 2 * .25, t, g, 0, .8)
def white(t, d, g=.08):      # the sound of nothing
    q = tt(d); X((np.sin(2 * np.pi * 1318 * q) + .5 * np.sin(2 * np.pi * 1976 * q + np.sin(2 * np.pi * .3 * q))) * np.minimum(q / .3, 1) * np.minimum((d - q) / .4, 1) * .22, t, g, 0, 1.); wind(t, d, g * .7)
def rainy(t0, d, g=.12): q = tt(d); X(hp(noise(d), 1800) * np.minimum(q / .04, 1) * np.minimum((d - q) / .06, 1), t0, g, 0, .1)
def thunder(t, g=.4): q = tt(1.6); X(lp(noise(1.6), 240) * np.exp(-q * 2.4) * (1 + .6 * np.sin(2 * np.pi * 7 * q)) * 3, t, g, 0, .5); X(hp(noise(.05), 1500) * np.exp(-tt(.05) * 60), t, g * .5)
def sparkle(t, g=.10): [X(hp(noise(.02), 4000) * np.exp(-tt(.02) * 180), t + .02 * i, g * (1 - i / 9), (-.4, .4)[i % 2], .2) for i in range(8)]; M(bell(91), t, g * .6, 0, .8)
def drums_(t, g=.16, n=4, dt=.115): [M(taiko((1, 2, 2, 1)[i % 4]), t + i * dt, g * (1.2 if i % 4 == 0 else .7), (-.2, .2)[i % 2], .2) for i in range(n)]
