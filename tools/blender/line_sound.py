# line_sound: the sound world of THE QUEUE, on top of race_sound: a tiny marching round (the tune chases its own tail, like the queue), shuffling feet, a whistle, a door, grass, an ice cream van.
from race_sound import *; import race_sound as _r
globals().update({k: v for k, v in vars(_r).items() if not k.startswith('__')})
CH.update({'Gq': (31, (55, 59, 62, 67)), 'Dq': (38, (54, 57, 62, 66)), 'Eq': (28, (55, 59, 64, 67)), 'Cq': (36, (55, 60, 64, 67)), 'Bq': (35, (54, 59, 62, 66)), 'Aq': (33, (55, 57, 60, 64))})
RND = ((67, 1), (71, 1), (74, 1), (71, 1), (69, 1), (74, 1), (78, 1), (74, 1), (76, 1.5), (74, .5), (71, 1), (67, 1), (72, 1), (71, 1), (69, 2))      # four bars; fits over itself one bar later, and ends where it starts
T = lambda i: W(i) - .05
def rnd(t0, t1, b, inst=None, g=.16, oc=0, off=0., pan=0.):
    """the round, again and again until t1; off = bars of delay (the second voice)"""
    t = t0 + off * 4 * b; i = 0; inst = inst or pizz
    while t < t1 - .05: p, d = RND[i % len(RND)]; M(inst(p + oc), t, g, pan, .35); t += d * b; i += 1
def march(t0, t1, bpm, chords=('Gq', 'Dq', 'Eq', 'Cq'), lv=1., voices=1, drums=True, inst=None, oc=0):
    b = 60 / bpm; k = 0
    while t0 + k * b < t1 - .05:
        t = t0 + k * b; root, tri = CH[chords[(k // 4) % len(chords)]]; M(pizz(root + 12 + (7 if k % 2 else 0)), t, .30 * lv, 0, .1); [M(pizz(n), t + b / 2, .09 * lv, p, .25) for n, p in ((tri[1], -.3), (tri[3], .3))]
        if drums: M(rim_(), t, .16 * lv, .2, .1); k % 4 == 3 and [M(rim_(), t + b * z, .10 * lv, .2, .1) for z in (.5, .75)]; k % 2 == 0 and M(kick(), t, .26 * lv, 0, .03)
        k += 1
    for v in range(voices): rnd(t0, t1, b, inst or (pizz if v % 2 == 0 else bell), (.17, .11, .10)[v] * lv, oc + (0, 12, 0)[v], v, (0, .35, -.35)[v])
@functools.lru_cache(None)
def rim_(): t = tt(.06); return (bp(noise(.06), 1400, 6000) * .7 + np.sin(2 * np.pi * 420 * t) * .5) * np.exp(-t * 70)
def shuffle(t0, d, g=.10, n=7): [X(bp(noise(.11), 500, 3800) * np.sin(np.pi * tt(.11) / .11), t0 + rng.uniform(0, max(.05, d - .1)), g * rng.uniform(.5, 1), rng.uniform(-.7, .7), .1) for _ in range(int(d * n))]
def onestep(t, g=.22): [X(lp(noise(.09), 900) * np.exp(-tt(.09) * 40) * 2, t + rng.uniform(0, .09), g * rng.uniform(.4, 1), rng.uniform(-.7, .7), .15) for _ in range(9)]      # the whole queue moves up by one
def pea(t, d=.45, g=.16): q = tt(d); f = 2250 + 130 * np.sign(np.sin(2 * np.pi * 27 * q)); X((np.sin(2 * np.pi * np.cumsum(f) / SR) + .25 * bp(noise(d), 1800, 5000)) * (.65 + .35 * np.sin(2 * np.pi * 27 * q)) * np.minimum(q / .01, 1) * np.minimum((d - q) / .05, 1), t, g, .1, .3)
def stretch(t, n=76, g=.14): M(bell(n), t, g, 0, 1.)
def pad_(t, d, ch='Gq', g=.14, cut=1200, a=.4, r=.5): root, tri = CH[ch]; P((root + 12,) + tri, t, d, g, cut, a, r)
def low_(t, d, root=28, g=.15): P((root, root + 12, root + 15, root + 19), t, d, g, 560, .4, .5)
def meadow(t0, t1, g=.10): wind(t0, t1 - t0, g * .7); [X(np.sin(2 * np.pi * np.cumsum(rng.uniform(3000, 4200) + 900 * np.sin(2 * np.pi * 21 * tt(.16))) / SR) * np.sin(np.pi * tt(.16) / .16), t0 + a + rng.uniform(0, .2), g * .35, rng.uniform(-.6, .6), .5) for a in np.arange(.3, max(.31, t1 - t0 - .3), .95)]
def lace(t, g=.14): [X(bp(noise(.14), 900, 5000) * np.sin(np.pi * tt(.14) / .14) ** 2, t + i * .22, g, (-.1, .1)[i % 2], .05) for i in range(3)]; click(t + .68, .5)
def icevan(t, g=.10, n=12):      # our own little van tune: the round on toy bells, slightly bent
    b = .15
    for p, d in RND[:n]: M(bell(p + 24), t, g, .25, .6); M(bell(p + 24), t + .012, g * .5, .25, .6); t += d * b
def doorknob(t, g=.5): click(t, g); creak(t + .08, .7, g * .22, 150, 260)
