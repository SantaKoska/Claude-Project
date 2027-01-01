# button_sound: the sound world of DON'T PRESS IT, on top of nine_sound/shsound: a toy orchestra in C, a star tune, the click and the warm light, an old television.
from nine_sound import *; import nine_sound as _n, shsound as _s
CH.update({'Am': (33, (52, 57, 60, 64)), 'G': (31, (50, 55, 59, 62)), 'Em': (28, (52, 55, 59, 64)), 'Cb': (36, (52, 55, 60, 64)), 'F6': (29, (53, 57, 60, 62)), 'Fm': (29, (53, 56, 60, 65)), 'D7': (38, (54, 57, 60, 62))})
STAR = ((67, 1), (72, 1), (74, .5), (76, 1.5), (79, 1), (76, 1), (74, 1), (72, 1), (69, 1), (72, 1), (74, .5), (76, 1.5), (74, 2))      # the tune of the roof; its last note (72) is kept for the end of the story
def star(t, b, inst=bell, g=.11, oc=0, n=99, pan=0.): tune(STAR[:n], t, b, inst, g, oc, pan)
def click(t, g=.5):      # a tiny, friendly mechanism
    X(bp(noise(.02), 1800, 7000) * np.exp(-tt(.02) * 260), t, g, 0, .1); X(np.sin(2 * np.pi * 320 * tt(.06)) * np.exp(-tt(.06) * 70), t + .004, g * .8, 0, .1); X(bp(noise(.02), 2600, 9000) * np.exp(-tt(.02) * 300), t + .055, g * .6, 0, .1)
def warm(t, d=2.2, g=.2):      # what nobody notices: a warm light between two backs
    P((60, 64, 67, 72, 76), t, d, g, 2200, .25, .9); choir((60, 67, 72, 76), t, d, .35 * g / .2, .5); q = tt(d); X(np.sin(2 * np.pi * 131 * q) * np.sin(np.pi * q / d) * (1 + .3 * np.sin(2 * np.pi * 5 * q)), t, .05)
def stamp(t, g=.6): X(lp(noise(.12), 900) * np.exp(-tt(.12) * 34) * 2.4, t, g); M(taiko(0), t, .45 * g); X(bp(noise(.03), 1500, 5000) * np.exp(-tt(.03) * 130), t, .3 * g)
def boing(t, g=.2, f=240): q = tt(.5); X(np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(2 * np.pi * 17 * q) * np.exp(-q * 5)) * (1 + .5 * q)) / SR) * np.exp(-q * 6), t, g, .2, .2)
def snore(t, g=.12, d=.75): q = tt(d); X(lp(saw(62 + 16 * np.sin(np.pi * q / d), q), 520) * (.6 + .4 * np.sin(2 * np.pi * 27 * q)) * np.sin(np.pi * q / d) ** 1.5, t, g, .1, .1)
def splash(t, d, g=.1): q = tt(d); X(bp(noise(d), 900, 5200) * (.65 + .35 * np.sin(2 * np.pi * 9 * q)) * np.minimum(q / .05, 1) * np.minimum((d - q) / .1, 1), t, g, 0, .15); [drip(t + i * .085, g * 1.1, (-.4, .4, 0)[i % 3]) for i in range(int(d / .085))]
def slurp(t, d=.6, g=.16): q = tt(d); u = q / d; n = noise(d); X((bp(n, 500, 1400) * (1 - u) + bp(n, 1500, 4200) * u) * (.5 + .5 * np.sin(2 * np.pi * 31 * q)) * np.minimum(q / .04, 1), t, g, 0, .05); pop(t + d, g * 1.2)
def beep(t, notes=(84, 88, 84, 91), dt=.07, g=.06): [X(np.sign(np.sin(2 * np.pi * hz(n) * tt(dt))) * .5 * np.minimum(tt(dt) / .003, 1) * np.minimum((dt - tt(dt)) / .01, 1), t + i * dt, g, 0, .15) for i, n in enumerate(notes)]
def level(t, root, g=.16): [M(bell(root + k), t + i * .055, g, (-.3, .3)[i % 2], .5) for i, k in enumerate((0, 4, 7, 12))]; P((root - 24, root - 12, root - 8, root - 5), t, .55, .16, 2400, .01, .2); pop(t, .22); M(clap(), t, .16)
def tvdown(t, g=.5):     # click, the picture falls in, a dying whistle
    d = .5; q = tt(d); X(np.sin(2 * np.pi * np.cumsum(60 + 1500 * np.exp(-q * 9)) / SR) * np.exp(-q * 5), t, g * .6, 0, .3); X(bp(noise(.2), 1500, 9000) * np.exp(-tt(.2) * 22), t, g * .6, 0, .2); q = tt(1.6); X(np.sin(2 * np.pi * np.cumsum(7800 * np.exp(-q * .35)) / SR) * np.exp(-q * 3.2), t + .05, g * .05, 0, .4); M(boom(2.4, 26, 90), t, g * 1.1)
def tvup(t, g=.4): d = .4; q = tt(d); X(np.sin(2 * np.pi * np.cumsum(80 + 1400 * (q / d) ** 2) / SR) * np.sin(np.pi * q / d), t, g * .5, 0, .3); X(bp(noise(.3), 900, 7000) * np.sin(np.pi * tt(.3) / .3) ** 2, t, g * .4, 0, .2)
