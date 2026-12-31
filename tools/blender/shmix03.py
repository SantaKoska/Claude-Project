# The Boy Who Broke the Night, Part 3: score, sound design and master -> build/shadow3/mix.wav.   python3 tools/blender/shmix03.py
import os, sys; os.environ['EP'] = '3'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shsound import *
def puff(t, g=.3, pan=0.): X(bp(noise(.22), 500, 5200) * np.exp(-tt(.22) * 20), t, g, pan, .3); X(np.sin(2 * np.pi * np.cumsum(620 * np.exp(-tt(.2) * 9) + 90) / SR) * np.exp(-tt(.2) * 20), t, g * .5, pan, .3)
def rumble(t0, d, g=.3): x = lp(noise(d), 95) * 4; q = tt(d); X(x * np.minimum(q / .3, 1) * np.minimum((d - q) / .4, 1), t0, g, 0, .1)
def trem(notes, t0, t1, g, br=.7):
    k = 0
    while t0 + k * .078 < t1: M(stac(notes[k % len(notes)], br), t0 + k * .078, g * (.6 + .4 * k * .078 / (t1 - t0)), .3 if k % 2 else -.3); k += 1
def sneaky(t0, t1, bpm, notes, g=.13):       # tiptoe: plucked strings and a soft bass
    b = 60 / bpm; k = 0
    while t0 + k * b / 2 < t1 - .03:
        M(pizz(notes[k % len(notes)]), t0 + k * b / 2, g, .3 if k % 2 else -.3, .5)
        if k % 4 == 0: M(bass(38 if k % 16 < 8 else 34, .28), t0 + k * b / 2, .26, 0, .08)
        k += 1
def wash(t0, d, g=.1, lo=200, hi=900): q = tt(d); X(bp(noise(d), lo, hi) * np.sin(np.pi * q / d) ** 2, t0, g, 0, .4)
def crunch(t, g=.2): X(bp(noise(.09), 1500, 7000) * np.exp(-tt(.09) * 45), t, g, .1, .1)
def drip(t, g=.12, pan=0.): X(np.sin(2 * np.pi * np.cumsum(900 + 1500 * tt(.09) / .09) / SR) * np.exp(-tt(.09) * 34), t, g, pan, .6)
SNK = (62, 69, 65, 68, 62, 70, 65, 61)
# --- cold open: Show me your face!
M(boom(2.0, 28, 90), 0, .6); M(crash(1.8), 0, .13); P((26, 38, 45), 0, 1.95, .34, 500, .05, .1); trem((62, 63, 68), 0, 2.0, .15); M(riser(1.1, 9000), .94, .30); F('dragon_roar', .72, .55, .9, .2, .4, .05, 1.1); whoosh(0, .5, .35, 200, 3000); whoosh(1.55, .5, .35, 300, 5000); buzz(0, 2.0, .02)
# --- three nights earlier: the city at golden hour, the walk
t = 2.04; M(boom(2.), t, .4); M(crash(), t, .12); P((46, 53, 58, 62, 65), t, 1.0, .20, 2200, .1, .3); choir((58, 62, 65, 70), t, .9, .6, .2); drive(3.0, 6.25, 112, ('Dm', 'Bb'), .8, fun=True); tune([(74, 1), (77, 1), (81, 1.5), (79, .5), (77, 1)], 3.05, 60 / 112, bell, .075); bed('crickets', 3.0, 7.4, .02)
for i in range(6): M(boom(1.0, 30, 60), 3.05 + i * .625, .30); F('rock_falling_03', 3.05 + i * .625, .10, .6, (-.3, .3)[i % 2], .5)      # its steps, far away
step(3.1, .10); [step(3.05 + i * .625, .16, -.2) for i in range(4)]
P((38, 45, 53, 56), 6.25, 1.25, .18, 600, .1, .2, 1.); [M(piano(n), 6.35 + i * .33, .12, 0, .8) for i, n in enumerate((69, 68, 65))]
# --- the lamps go out
for i in range(12): a = 7.56 + .115 * (i + 1); clunk(a, .14 + .022 * i); puff(a, .10 + .012 * i, (-.5, .5)[i % 2])
P((37, 49, 56), 7.5, 1.65, .20, 700, .2, .1, 1.); bed('engine', 7.5, 7.6, .0); M(riser(1.5, 5000), 7.6, .16)
for i in range(5): a = 9.22 + .27 * i; clunk(a, .55); M(taiko(i % 2), a, .42, 0, .3); M(stac((62, 61, 60, 59, 58)[i], .8), a, .25, 0, .4)
P((34, 46, 53, 58), 9.2, 1.8, .16, 700, .1, .3)
# --- Wick and the small footprints
bed('crickets', 11.0, 15.2, .04); P((38, 50, 57), 11.1, 3.9, .11, 600, .6, .4); sneaky(11.1, 13.2, 104, SNK, .10); [drip(a, .10, p) for a, p in ((11.4, .3), (12.3, -.3), (13.5, .2), (14.3, -.2))]; [M(piano(n), 13.3 + i * .42, .12, 0, .9) for i, n in enumerate((74, 73, 70, 69))]; F('metal_hit_01', 11.05, .10, 1.5, -.3, .4)
# --- so we hunted
t = 15.25; M(boom(), t, .55); M(crash(), t, .15); war(t, 19.25, 138, ('Dm', 'Bb'), .85); [step(15.3 + i * .24, .30, (-.3, .3)[i % 2]) for i in range(4)]
F('howl', 16.3, .32, 1.05, .3, .5); [step(16.32 + i * .105, .24, .3) for i in range(13)]; whoosh(16.7, .5, .22); F('bear_1', 17.95, .6, .7, .2, .4); wash(17.75, 1.6, .12, 150, 700); F('dog_growl', 18.8, .2, .6, .3, .3)
t = 19.33; [M(bass((38, 45)[i % 2], .2), t + i * .26, .30, 0, .1) for i in range(8)]; [M(pizz((62, 65, 68, 65)[i % 4] + 12), t + (i + .5) * .26, .13, .3) for i in range(8)]; [crunch(19.65 + i * .37, .22) for i in range(5)]; [crunch(19.85 + i * .33, .10) for i in range(5)]; F('cute_05', 20.3, .24, .9, .4, .3)
# --- night one, night two
for t, o in ((21.46, 22.25), (22.96, 23.82)): M(taiko(0), t, .5, 0, .3); bed('crickets', t, t + 1.5, .05, 1, 0, .05, .05); sneaky(t + .12, o, 116, SNK, .12); clunk(o, .7); [puff(o + .05 * i, .16, (-.5, .5)[i % 2]) for i in range(8)]; M(bass(37, .5), o + .02, .4, 0, .1); M(pizz(61), o + .30, .16); M(pizz(60), o + .45, .16)
F('snarls', 23.0, .12, .5, -.3, .3, 3, .8); F('ooo', 22.55, .12, 1.4, -.2, .3)
# --- every morning I was so tired: splash; wet boots
tune([(74, 1), (72, 1), (69, 1.5)], 24.66, .34, bell, .07); P((46, 53, 58, 62), 24.62, 1.4, .10, 900, .3, .3); X(bp(noise(.35), 300, 2600) * np.exp(-tt(.35) * 13), 25.12, .42, .1, .3); X(np.sin(2 * np.pi * np.cumsum(240 * np.exp(-tt(.2) * 9)) / SR) * np.exp(-tt(.2) * 14), 25.12, .3); [drip(25.4 + i * .17, .05, .2) for i in range(3)]; F('snarls', 25.5, .07, .55, .1, .3, 3.0, .6)
P((38, 45, 53, 56), 26.1, 1.35, .15, 500, .3, .2, 1.); [drip(26.35 + i * .62, .20, .2) for i in range(3)]; [M(piano(n), 26.2 + i * .4, .10, 0, .9) for i, n in enumerate((74, 73, 68))]
# --- night three: one lamp left
t = 27.5; M(taiko(0), t, .6, 0, .3); M(boom(3., 26, 80), t, .6); P((26, 38, 50), t, 5.7, .22, 420, .3, .5); choir((50, 57, 62), 28.46, 1.4, .5, .4); buzz(28.46, 1.35, .02); whoosh(27.5, .9, .3, 80, 1200); [M(heart(), 28.5 + i * .72, .42) for i in range(6)]; F('dragon_roar', 28.9, .20, .36, 0, .6, .1, .9, 500); trem((50, 51), 29.8, 33.2, .08, .4); rumble(31.4, 1.9, .35); F('dragon_roar', 31.7, .30, .38, 0, .5, .1, 1.2, 700); buzz(31.5, 1.8, .035); M(braam(25, 1.7), 31.55, .22, 0, .5)
# --- I closed my eyes: everything goes far away
P((62, 69, 74), 33.3, 2.4, .05, 1400, .6, .8); [M(bell(n), 33.45 + i * .45, .05, 0, 1.) for i, n in enumerate((81, 77, 74, 69, 65))]; M(boom(1.8, 26, 50), 35.68, .5)
# --- Show me your face! again
t = 36.71; M(boom(2.0, 28, 90), t, .7); M(crash(1.8), t, .15); trem((62, 63, 68), t, 38.85, .17); P((26, 38, 45), t, 2.05, .34, 500, .03, .05); F('dragon_roar', 36.75, .6, .95, -.2, .4, .05, 1.1); whoosh(37.65, .6, .35, 300, 5000); M(riser(1.2, 9000), 37.75, .34)
t = 38.95; M(boom(1.8, 30, 100), t, .6); F('breath', t, .35, 1.25, 0, .3); whoosh(39.1, .4, .22, 300, 3000); [M(piano(n), 39.99 + i * .36, .13, 0, .9) for i, n in enumerate((62, 68, 67, 61))]; P((37, 49, 56), 39.9, 1.6, .16, 600, .4, .1, 1.); [M(heart(), 40.0 + i * .5, .5) for i in range(3)]
t = 41.54; M(boom(3., 26, 100), t, .9); M(braam(25, 1.5), t, .42, 0, .5); choir((49, 56, 61, 64), t, .5, 1.0, .03); P((38, 50, 53), 42.05, 1.15, .14, 500, .05, .3); M(piano(50), 42.1, .2, 0, .9); M(piano(49), 42.7, .16, 0, .9)
# --- it used to copy me. Now I copied it
sneaky(43.25, 44.45, 100, (62, 68, 61, 67), .11); [step(43.35 + i * .33, .2) for i in range(4)]; [puff(43.4 + i * .22, .18, (-.5, .5)[i % 2]) for i in range(5)]
t = 44.5; P((46, 53, 58, 62, 65), t, 1.3, .20, 1900, .03, .1); tune([(77, 1), (81, 1), (86, 1)], t + .05, .28, bell, .09); t = 45.88; P((37, 44, 49, 52), t, 1.55, .26, 600, .03, .1, 1.); M(boom(2.2, 26, 70), t, .55); M(bell(79), t + .4, .05, 0, 1.); whoosh(t, .7, .4, 70, 900); dark(46.2, .9, .3)
# --- What do you want?! ... Turn it off
t = 47.46; M(taiko(0), t, .6, 0, .3); drive(t, 48.6, 138, ('Dm',), .6, fun=False); whoosh(48.55, .6, .5, 60, 900); M(boom(2.6, 26, 80), 48.62, .7); F('dragon_roar', 48.65, .35, .34, 0, .5, .1, .8, 500)
rumble(49.2, 1.7, .55); P((25, 37), 49.2, 1.7, .36, 260, .1, .1); [F('glass', 49.3 + i * .16, .10, .55 + .06 * i, (-.7, .7)[i % 2], .4, .0, .12) for i in range(8)]; [F('metal_hit_01', 49.4 + i * .21, .08, 1.3, (.6, -.6)[i % 2], .4) for i in range(6)]
t = 50.92; [step(50.95 + i * .21, .34) for i in range(6)]; trem((62, 63), t, 52.15, .14)
# --- nobody had ever asked it
P((46, 53, 58, 62), 52.2, 2.6, .12, 900, .5, .5); [M(piano(n), 52.3 + i * .42, .15, (-.2, .2)[i % 2], .8) for i, n in enumerate((62, 65, 69, 70, 69, 65))]; F('dragon_roar', 53.8, .13, .46, 0, .6, .2, .7, 600)
[M(piano(n), 54.95 + i * .32, .15, 0, .8) for i, n in enumerate((67, 69, 74))]; buzz(55.96, 1.0, .03); P((45, 57, 61, 64), 55.0, 1.6, .10, 1300, .4, .05); F('metal_hit_01', 56.72, .30, 1.6, .2, .5); puff(56.98, .5); X(np.sin(2 * np.pi * np.cumsum(420 * np.exp(-tt(.7) * 4) + 40) / SR) * np.exp(-tt(.7) * 5), 56.75, .22, 0, .5)
# --- black. one star. then all of them
M(bell(98), 58.07, .20, 0, 1.); M(bell(93), 58.36, .09, .3, 1.); [M(bell(n), 58.62 + i * .055, .035 + .002 * i, rng.uniform(-.9, .9), 1.) for i, n in enumerate((74, 81, 86, 77, 89, 93, 86, 98, 81, 101, 93, 89, 98, 105, 86, 93, 101, 98, 89, 105, 93, 98))]
t = 58.68; choir((50, 57, 62, 66, 69), t, 3.3, 1.05, .5); P((38, 50, 57, 62, 66, 69), t, 3.3, .26, 2200, .5, .4); M(boom(3.2, 26, 60), t, .55); tune([(74, 1), (78, 1), (81, 1.6), (86, 2.2)], 58.95, .42, bell, .10)
t = 60.90; M(boom(3.4, 24, 90), t, 1.0); F('cave_in', t, .45, .6, 0, .5, 0, 1.6); F('rock_falling_01', t + .15, .35, .6, .4, .5); rumble(t, 1.4, .5); [M(taiko(0), t + a, .4, 0, .4) for a in (0, .55)]
# --- it only wanted to come home
P((43, 50, 55, 59, 62), 62.08, 2.4, .16, 1200, .5, .5); P((38, 50, 57, 62, 66), 64.55, 2.6, .18, 1500, .4, .5); tune([(74, 1.5), (71, 1), (69, 1.5), (67, 2), (66, 1.5), (69, 1), (74, 3)], 62.2, .42, piano, .13); choir((62, 66, 69), 64.6, 2.4, .5, .8); [M(bell(n), 66.75 + i * .14, .06, .2, .9) for i, n in enumerate((81, 86, 90))]
for t, r in ((67.25, 1.), (68.5, 1.25), (69.5, 1.5)): whoosh(t + .05, .9, .30 / r, 90 * r, 1400 * r); X(np.sin(2 * np.pi * np.cumsum(np.linspace(70, 330, int(.9 * SR)) * r) / SR) * np.sin(np.pi * tt(.9) / .9)[:int(.9 * SR)] * .5, t + .05, .16, 0, .5); M(bell(int(74 + 7 * r)), t + .1, .09, 0, .9)
drive(67.3, 70.7, 100, ('Bb', 'F'), .55, drums=False, fun=True); step(70.3, .16, .3)
t = 70.75; P((46, 53, 58, 62, 65, 70), t, 1.5, .24, 2100, .2, .5); choir((58, 62, 65, 70), t, 1.4, .8, .3); tune([(77, 1), (81, 1), (84, 1), (89, 2)], t + .05, .30, bell, .09)
# --- morning
drive(72.17, 76.75, 116, ('F', 'C', 'Bb', 'F'), .85, fun=True); tune([(77, 1), (81, 1), (84, 1.5), (82, .5), (81, 1), (79, 1), (77, 2)], 72.2, 60 / 116, bell, .085); [step(72.25 + i * .59, .22) for i in range(3)]; [M(bell(n), 73.62 + i * .09, .05, 0, .6) for i, n in enumerate((84, 89))]
laughs(75.45, 76.4, .10); F('cute_05', 75.9, .22, 1.1, .4, .3); M(pizz(86), 76.55, .22, 0, .5); M(bell(98), 76.57, .10, .2, .8)
# --- so why do you still light the lamps?
bed('crickets', 76.85, 85.6, .03); P((38, 50, 57, 65), 76.85, 2.3, .13, 900, .4, .4); M(bell(81), 77.47, .16, .3, .8); X(hp(noise(.2), 3500) * np.exp(-tt(.2) * 26), 77.45, .12, .3, .3); [M(piano(n), 77.9 + i * .4, .12, 0, .8) for i, n in enumerate((69, 72, 74))]
P((37, 49, 56, 63), 79.25, 2.0, .16, 600, .5, .2); [M(heart(), 79.4 + i * .66, .42) for i in range(6)]; [wash(79.3 + i * 1.7, 2.2, .10, 150, 900) for i in range(4)]; whoosh(80.1, .9, .15, 200, 1200)
t = 81.25; rumble(t, 4.2, .35); P((25, 37, 44), t, 4.2, .30, 300, .6, .3); P((73, 74), 81.6, 3.6, .05, 5000, 1.4, .2, 1.); M(boom(3., 26, 90), 82.05, .75); M(braam(25, 2.4), 82.05, .40, 0, .5); choir((49, 56, 61, 64), 82.05, 1.2, .8, .1); F('dragon_roar', 82.1, .28, .32, 0, .6, .1, 1.2, 600)
for t, n in ((83.67, 26), (84.02, 27), (84.32, 28)): M(boom(2.0, 28, 90), t, .65); M(taiko(0), t, .6, 0, .3); M(braam(n, 1.3), t, .30, 0, .5)
M(riser(1.0, 9000), 84.35, .22)
if __name__ == '__main__':
    master([(S_(0) - .05, E_(0) + .05), (S_(22) - .05, E_(22) + .05), (S_(29) - .05, E_(29) + .05), (S_(31) - .05, E_(31) + .05), (S_(30) - .05, E_(30) + .1), (S_(37) - .05, E_(38) + .1)], [(35.95, 36.62, .06), (57.32, 58.0, .03)],
           [('cold', 0, 2), ('walk', 3, 7.4), ('lamps', 7.5, 11), ('prints', 11.1, 15.2), ('hunt', 15.3, 21.4), ('nights', 21.5, 24.5), ('morning', 24.7, 27.4), ('last', 27.5, 33.2), ('eyes', 33.3, 36), ('again', 36.7, 41.5), ('me', 41.6, 47.4), ('want', 47.5, 52.1), ('asked', 52.2, 57.2), ('stars', 58.1, 62), ('home', 62.1, 67.2), ('smaller', 67.3, 72.1), ('sunrise', 72.2, 76.8), ('why', 76.9, 81.2), ('sea', 81.3, 85.7)])
