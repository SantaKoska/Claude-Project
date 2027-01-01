# gravity_sound: the sound world of THE GRAVITY BILL, on top of race_sound: a tune that climbs when people float and comes down when they land, slide whistles, ropes, a letterbox, snow, an iron-shoed man, a big machine.
from race_sound import *; import race_sound as _r
globals().update({k: v for k, v in vars(_r).items() if not k.startswith('__')})
CH.update({'Dg': (38, (54, 57, 62, 66)), 'Ag': (33, (52, 57, 61, 64)), 'Bg': (35, (54, 59, 62, 66)), 'Gg': (31, (55, 59, 62, 67)), 'Eg': (28, (55, 59, 64, 67)), 'Fg': (30, (54, 57, 61, 66))})
UP = ((62, 1), (64, 1), (66, 1), (69, 1), (71, 2), (69, 2), (66, 1), (69, 1), (71, 1), (74, 1), (76, 2), (74, 2), (71, 1), (74, 1), (76, 1), (78, 1), (81, 4))      # the floating tune: three steps up, never down for long
DN = ((81, 1), (78, 1), (76, 1), (74, 1), (76, 2), (71, 2), (74, 1), (71, 1), (69, 1), (66, 1), (69, 2), (64, 2), (66, 1), (64, 1), (62, 1), (57, 1), (62, 4))      # the same tune coming home
T = lambda i: W(i) - .05
@functools.lru_cache(None)
def harpn(n): t = tt(1.4); f = hz(n); return sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * (2.6 + 1.9 * r)) / r ** 1.6 for r in range(1, 6)) * np.minimum(t / .002, 1)
def up_(t, b=.2, inst=None, g=.16, n=17, oc=0, a=0): tune(UP[a:a + n], t, b, inst or harpn, g, oc)
def dn_(t, b=.2, inst=None, g=.16, n=17, oc=0, a=0): tune(DN[a:a + n], t, b, inst or harpn, g, oc)
def slide(t, d=.7, f0=420, f1=1300, g=.10): q = tt(d); u = q / d; f = f0 * (f1 / f0) ** (u * u * (3 - 2 * u)) * (1 + .012 * np.sin(2 * np.pi * 6 * q)); ph = 2 * np.pi * np.cumsum(f) / SR; X((np.sin(ph) + .12 * np.sin(3 * ph) + .05 * noise(d)) * np.minimum(q / .04, 1) * np.minimum((d - q) / .08, 1), t, g, .1, .35)
def town(t0, t1, bpm, chords=('Dg', 'Ag', 'Bg', 'Gg'), lv=1., drums=True, mel=None, oc=0, arp=True):
    """bass and off-beats; arp = a small climbing figure on every bar"""
    b = 60 / bpm; k = 0
    while t0 + k * b < t1 - .05:
        t = t0 + k * b; root, tri = CH[chords[(k // 4) % len(chords)]]; M(pizz(root + 12 + (7 if k % 2 else 0)), t, .30 * lv, 0, .1); [M(pizz(n), t + b / 2, .09 * lv, p, .25) for n, p in ((tri[1], -.3), (tri[2], .1), (tri[3], .3))]
        if arp: [M(harpn(tri[(k + j) % 4] + 12), t + b * j / 2, .06 * lv, (-.4, .4)[j], .5) for j in (0, 1)]
        if drums: M(hat(k % 2 == 1), t, .10 * lv, .3, .05); k % 4 in (0, 2) and M(kick(), t, .32 * lv, 0, .03); k % 4 == 2 and M(clap(), t, .11 * lv, .1, .2)
        k += 1
    if mel: tune([x for x in mel], t0, b / 2, harpn, .17 * lv, oc)
def floaty_(t0, t1, ch=('Dg', 'Gg'), g=.14, bar=1.8):      # weightless: pads that swell, harp drops that rise
    t = t0; i = 0
    while t < t1 - .1: d = min(bar, t1 - t); root, tri = CH[ch[i % len(ch)]]; P((root + 12,) + tri, t, d + .2, g, 1500, .5, .6); [M(harpn(tri[j % 4] + 12 * (1 + j // 4)), t + j * bar / 7, .05, -.6 + .2 * j, .9) for j in range(7) if t + j * bar / 7 < t1]; t += bar; i += 1
def letter(t, g=.3): X(np.sin(2 * np.pi * 900 * tt(.1)) * np.exp(-tt(.1) * 50) + bp(noise(.1), 1500, 6000) * np.exp(-tt(.1) * 45), t, g * .7, 0, .1); X(bp(noise(.22), 1500, 8000) * np.sin(np.pi * tt(.22) / .22), t + .06, g * .5); X(lp(noise(.12), 900) * np.exp(-tt(.12) * 30) * 2, t + .3, g * .8, 0, .1)
def rope_(t, d=.5, g=.16): creak(t, d, g, 120, 220); X(bp(noise(d), 300, 1400) * np.abs(np.sin(2 * np.pi * 9 * tt(d))) * np.sin(np.pi * tt(d) / d), t, g * .6)
def nail(t, n=3, dt=.3, g=.4): [(X(np.sin(2 * np.pi * (1250 + 60 * i) * tt(.16)) * np.exp(-tt(.16) * 26) + lp(noise(.16), 1600) * np.exp(-tt(.16) * 50) * 1.5, t + i * dt, g, .1, .2)) for i in range(n)]
def iron(t, g=.5): X(lp(noise(.3), 700) * np.exp(-tt(.3) * 18) * 2, t, g, 0, .2); X(np.sin(2 * np.pi * 174 * tt(.5)) * np.exp(-tt(.5) * 9) + .4 * np.sin(2 * np.pi * 433 * tt(.5)) * np.exp(-tt(.5) * 12), t, g * .6, 0, .3)
def machine_(t0, d, g=.10, f=55, f1=None): q = tt(d); ff = np.linspace(f, f1 or f, len(q)); ph = np.cumsum(ff) / SR; X(lp(np.sign(np.sin(2 * np.pi * ph)) + .6 * np.sign(np.sin(2 * np.pi * ph * 1.5)), 420) * (.8 + .2 * np.sin(2 * np.pi * 4 * q)) * np.minimum(q / .15, 1) * np.minimum((d - q) / .15, 1), t0, g, 0, .25)
def powerdown(t, d=1.2, g=.22): q = tt(d); f = 320 * np.exp(-q * 2.6) + 30; X(lp(saw(1, np.cumsum(f) / SR), 1500) * np.minimum(q / .01, 1) * (1 - q / d), t, g, 0, .3)
def powerup(t, d=1.6, g=.18): q = tt(d); f = 45 + 260 * (q / d) ** 2; X(lp(saw(1, np.cumsum(f) / SR), 1600) * np.sin(np.pi * q / d) ** .5, t, g, 0, .3)
def snowfx(t, g=.35, d=.9): X(lp(noise(d), 1500) * np.exp(-tt(d) * 4) * 2, t, g, 0, .2); X(bp(noise(d), 2500, 9000) * np.exp(-tt(d) * 6), t, g * .4, 0, .3)
def moo(t, g=.2, d=.9): q = tt(d); u = q / d; f = 150 + 45 * np.sin(np.pi * u) - 25 * u; ph = np.cumsum(f) / SR; X(lp(saw(1, ph), 300 + 700 * 1) * (.5 + .5 * np.sin(np.pi * u)) * np.sin(np.pi * u) ** .6, t, g, rng.uniform(-.5, .5), .35)
def thump(t, g=.5): X(lp(noise(.25), 420) * np.exp(-tt(.25) * 20) * 3 + np.sin(2 * np.pi * 70 * tt(.25)) * np.exp(-tt(.25) * 16), t, g, 0, .1)
def soupfx(t, g=.14): [drip(t + i * .16, g, (-.3, .3)[i % 2]) for i in range(5)]
def meow(t, g=.16, d=.6): q = tt(d); u = q / d; f = 520 + 330 * np.sin(np.pi * u ** .7); ph = 2 * np.pi * np.cumsum(f) / SR; X((np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * np.sin(np.pi * u) ** .7, t, g, .2, .25)
def lowg(t, d, root=33, g=.15): P((root, root + 12, root + 15, root + 19), t, d, g, 600, .4, .5)
