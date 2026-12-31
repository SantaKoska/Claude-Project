# nine_sound: the sound world of NINE PEOPLE, on top of shsound.py: tiptoe strings, a clock, a counting tune of nine notes (the ninth is home), radio, paint and doors.
from shsound import *
NINE = (62, 65, 69, 72, 74, 77, 81, 84, 86)
def count(t, dt, n=9, g=.13, up=0):          # one note per head; with only eight people the tune stops one note short of home
    for i in range(n): M(bell(NINE[i] + up), t + i * dt, g * (.8 + .05 * i), (-.5, .5)[i % 2], .6); M(pizz(NINE[i] + up), t + i * dt, g * 1.3, (-.5, .5)[i % 2], .3); X(np.sin(2 * np.pi * np.cumsum(500 + 900 * tt(.05) / .05) / SR) * np.exp(-tt(.05) * 60), t + i * dt, .10, 0, .1)
def tick(t0, t1, dt=.5, g=.09):
    k = 0
    while t0 + k * dt < t1: X(bp(noise(.03), 1800, 5200) * np.exp(-tt(.03) * 160) + .5 * np.sin(2 * np.pi * (1900 if k % 2 else 1450) * tt(.03)) * np.exp(-tt(.03) * 190), t0 + k * dt, g, .25, .5); k += 1
def tiptoe(t0, t1, bpm, notes, g=.12, bs=(38, 38, 34, 33)):
    b = 60 / bpm; k = 0
    while t0 + k * b / 2 < t1 - .03:
        n = notes[k % len(notes)]
        if n: M(pizz(n), t0 + k * b / 2, g, .3 if k % 2 else -.3, .5)
        if k % 4 == 0: M(bass(bs[(k // 8) % len(bs)], .24), t0 + k * b / 2, .24, 0, .08)
        if k % 4 == 2: M(hat(), t0 + k * b / 2, .05, .3, .05)
        k += 1
TIP = (62, 0, 65, 64, 62, 0, 57, 0, 58, 0, 62, 61, 57, 0, 61, 64)
def trem(notes, t0, t1, g, br=.7):
    k = 0
    while t0 + k * .078 < t1: M(stac(notes[k % len(notes)], br), t0 + k * .078, g * (.6 + .4 * k * .078 / (t1 - t0)), .3 if k % 2 else -.3); k += 1
def squelch(t, g=.12, d=.09): X(bp(noise(d), 700, 4200) * np.exp(-tt(d) * 30), t, g, .1, .05); X(np.sin(2 * np.pi * (1150 if g < .13 else 900) * tt(.03)) * np.exp(-tt(.03) * 60), t, g * .5, .1, .05)
def static(t0, d, g=.05): q = tt(d); X(bp(noise(d), 900, 4200) * (.7 + .3 * np.sin(2 * np.pi * 7 * q)) * np.minimum(q / .03, 1) * np.minimum((d - q) / .05, 1), t0, g, 0, .05)
def alarm(t0, t1, g=.10):
    k = 0
    while t0 + k * .36 < t1 - .05: d = .22; X(np.sign(np.sin(2 * np.pi * (880 if k % 2 else 740) * tt(d))) * .4 * np.minimum((d - tt(d)) / .03, 1), t0 + k * .36, g, 0, .3); k += 1
def paper(t, d=.35, g=.12): X(bp(noise(d), 1500, 7000) * np.sin(np.pi * tt(d) / d) * (.6 + .4 * np.sin(2 * np.pi * 21 * tt(d))), t, g, -.1, .1)       # a brush on canvas
def brush(t0, t1, g=.10):
    k = 0
    while t0 + k * .31 < t1 - .1: paper(t0 + k * .31, .24, g * (1 if k % 2 else .75)); k += 1
def slam(t, g=.8): M(boom(1.8, 30, 110), t, .55 * g); F('hit_05', t, .7 * g, .42, 0, .6); F('metal_hit_01', t + .01, .35 * g, .5, 0, .6)
def bolt(t, g=.4): F('metal_falling_03', t, g * .5, .8, 0, .4, 0, .35); F('metal_hit_01', t + .22, g, .7, 0, .5)
def blip(t, g=.12, f=1250): X(np.sin(2 * np.pi * f * tt(.05)) * np.exp(-tt(.05) * 30), t, g, 0, .1)
def pop(t, g=.2): X(np.sin(2 * np.pi * np.cumsum(300 + 900 * np.exp(-tt(.09) * 40)) / SR) * np.exp(-tt(.09) * 30), t, g, 0, .15)
def creak(t, d=.7, g=.12, f0=180, f1=330): q = tt(d); ph = np.cumsum(np.linspace(f0, f1, len(q)) * (1 + .05 * np.sin(2 * np.pi * 9 * q))) / SR; X(lp((ph % 1 - .5) * np.minimum(q / .05, 1) * np.minimum((d - q) / .1, 1) * (.6 + .4 * np.sin(2 * np.pi * 17 * q)), 1600), t, g, 0, .5)
def crunch(t, g=.2): X(bp(noise(.09), 1500, 7000) * np.exp(-tt(.09) * 45), t, g, .1, .1)
def tinkle(t, n=6, g=.08, sp=.1): [F('glass', t + i * sp * (1 + .5 * ((i * 7) % 3)), g * (1 - i / (n + 3)), 1.1 + .1 * ((i * 5) % 4), (-.6, .6)[i % 2], .5, 0, .16) for i in range(n)]
def rumble(t0, d, g=.3): x = lp(noise(d), 95) * 4; q = tt(d); X(x * np.minimum(q / .3, 1) * np.minimum((d - q) / .4, 1), t0, g, 0, .1)
def wash(t0, d, g=.1, lo=200, hi=900): q = tt(d); X(bp(noise(d), lo, hi) * np.sin(np.pi * q / d) ** 2, t0, g, 0, .4)
def splat(t, g=.22, p=0.): X(lp(noise(.10), 1500) * np.exp(-tt(.10) * 38) * 2 + np.sin(2 * np.pi * np.cumsum(260 * np.exp(-tt(.10) * 22) + 60) / SR) * np.exp(-tt(.10) * 34), t, g, p, .2)     # a wet, painted boot
def drip(t, g=.12, p=0.): X(np.sin(2 * np.pi * np.cumsum(700 + 900 * np.minimum(tt(.12) / .05, 1)) / SR) * np.exp(-tt(.12) * 34), t, g, p, .5)
def wind(t0, d, g=.12): q = tt(d); X(bp(noise(d), 300, 1500) * (.6 + .4 * np.sin(2 * np.pi * 1.7 * q)) * np.sin(np.pi * q / d) ** .6, t0, g, 0, .3)
