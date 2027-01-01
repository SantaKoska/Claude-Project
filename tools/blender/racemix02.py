# THE HUNDRED-YEAR RACE, Part 2: score, sound design and master -> build/race2/mix.wav.   python3 tools/blender/racemix02.py
import os, sys; os.environ['SER'] = 'race'; os.environ['EP'] = '2'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from race_sound import *
# --- the nothing behind her
M(boom(2.2, 30, 90), 0, .5); drive(0, 3.85, 150, ('Emr', 'Cr'), 1.); feet(.05, 3.9); fire(0, 3.9, .04); erase(.2, 1.4, .16); erase(1.9, 1.3, .14); brass((52, 59, 64), 0, .8, .2); t = W(1, 5) - .1; M(taiko(0), t, .5); M(stac(52, 1), t, .3)
t = W(2) - .05; drive(t, 5.7, 150, ('Emr',), .8); feet(t, 5.75); erase(t + .2, 1.5, .2); t = W(3) - .05; white(t, 1.1, .12); paper(t, .5, .2); scribble(t + .1, .6, .05)
# --- she reads the torch
t = W(4) - .1; drive(t, 9.75, 150, ('Cr', 'D'), .7, drums=False); feet(t, 11., 5.2, .07); fire(t, 8, .05); tiptoe(t + .2, 11., 150, (67, 0, 71, 74, 71, 0, 67, 0), .10, (48, 48, 50, 47)); race(t + .1, .40, piano, .13, 0, 6)
t = W(6) - .05; P((48, 55, 60, 64, 67), t, 2., .2, 1600, .2, .3); [F('metal_hit_01', t + i * .22, .04, 2.8, 0, .5, 0, .15) for i in range(4)]; h = (S_(6) + E_(6)) / 2; scribble(h, 1.0, .20, 15); whoosh(h - .1, .5, .3); M(crash(1.4), h, .10); star(h + .05, .12, bell, .16, 0, 7); choir((60, 64, 67, 71), h, 1.1, .32, .1)
t = W(7) - .05; P((50, 54, 57, 62), t, 1.9, .18, 1500, .1, .3); [scribble(13.95 + i * .2, .18, .18, 17) for i in range(4)]; [pop(13.95 + i * .2, .16) for i in range(4)]; feet(13.9, 15)
t = W(8) - .05; drive(t, 16.5, 150, ('Emr',), .8); feet(t, 17.8, 5.6, .08); t = W(9) - .05; M(boom(2.4, 30, 80), t, .5); choir((59, 62, 67, 71), t, 1.25, .45, .15); P((43, 55, 59, 62, 67), t, 1.25, .2, 2000, .05, .3); whoosh(t, .9, .35, 300, 2500); scribble(t + .1, .9, .10)
# --- Oli
def oli(t, t1, n=99): whoosh(t - .1, .25, .25); drive(t, t1, 150, ('Gr', 'Cr', 'D', 'Gr'), .95, fun=True); cheer(t, 2.9, .20); feet(t, t1, g=.06); feet(t + .07, t1, 6.4, .05); race(t + .05, 60 / 150, bell, .14, 0, n); [pop(t + .3 + i * .5, .10) for i in range(4)]; F('giggle', t + 2.75, .09, 1.15, 0, .2, .2, .9)
oli(W(10) - .05, 23.2, 9); t = W(12) - .05; boing(t, .2); [drums_(W(13) - .05 + i * .48, .26) for i in range(2)]; M(bell(86), W(13, 3), .2, 0, .9); cheer(t, 2.2, .2)
t = W(14) - .05; drive(t, 26.85, 150, ('Cr', 'Gr'), .55, fun=True, drums=False); feet(t, 26.9, g=.06); t = W(15) - .02; wash(t, 1.1, .16, 300, 1600); M(bell(79), t, .17, 0, 1.); M(pizz(74), W(16, 2), .25); boing(W(16, 2) + .1, .10)
# --- she trips
t = W(17) - .05; drive(t, t + .3, 150, ('Emr',), 1.); F('hit_05', t + .30, .5, .7); X(lp(noise(.3), 500) * np.exp(-tt(.3) * 12) * 2, t + .30, .5); whoosh(t + .35, 1.1, .3, 200, 1400); trem((64, 68, 71), t + .35, W(18) - .15, .11, .6); [M(heart(), a, .6) for a in (27.6, 28.15)]
t = W(18) - .05; F('metal_falling_03', t - .1, .4, 1., .1, .4, 0, .8); F('metal_hit_01', t + .05, .3, 1.3, .1, .4); white(t + .3, W(21) - t - .2, .11); [M(tick_ if 0 else pizz(84), t + .15 + i * .5, .15) for i in range(3)]; q = tt(1.3); X(lp(noise(1.3), 420) * np.exp(-q * 2) * 2, t, .08); erase(t + .5, 1.1, .2); [drums_(29.45 + i * .3, .18 - .07 * i, 3 - i, .13) for i in range(2)]
P((45, 52, 57, 60), W(19), 3.9, .14, 700, .4, .6); pn(((72, 30.0), (71, 30.6), (67, 31.2), (64, 31.8), (69, 32.35), (68, 33.0)), .17); [M(heart(), a, g) for a, g in ((30.3, .5), (31.2, .55), (32.3, .7), (33.0, .6))]; erase(W(20) + .1, 1.0, .3); scribble(W(20), .5, .08, 9); M(boom(2., 28, 60), W(20) + .85, .4)
# --- it all comes back
t = W(21) - .05; F('metal_hit_01', t + .3, .25, 1.6, 0, .3); whoosh(t + .2, .4, .3); M(riser(1.5, 7000), t, .3); [M(taiko(1), t + .3 + i * .2, .2 + .05 * i) for i in range(6)]; feet(t + .75, 36.5, 6.2, .10); fire(t + .3, 2.6, .05)
t = W(22) - .05; M(crash(1.8), t, .13); [scribble(t + i * .16, .15, .22, 18) for i in range(6)]; drive(t, 36.55, 150, ('Gr',), 1.05); choir((59, 62, 67, 71), t, 1.3, .36, .05); [drums_(t + .5 + i * .4, .28) for i in range(2)]; cheer(t + .4, 1.4, .24); brass((62, 67, 71, 74), t, .7, .22)
oli(W(23) - .05, 39.95, 9)          # the very same music, note for note
# --- the same morning
t = W(25) - .05; cheer(t, 1.2, .10); P((40, 52, 55, 59), t, 1.3, .18, 800, .05, .4); M(piano(64), t + .1, .2, 0, 1.); M(piano(63), t + .6, .2, 0, 1.); M(boom(1.8, 30, 60), t, .35)
t = W(26) - .05; P((45, 52, 57, 60, 64), t, 5.1, .15, 1000, .3, .4); tune(RACE[:9], t + .1, .5, piano, .17); night(t, 46.2, .012); [M(bell(n), t + 1.1 + i * .5, .08, 0, 1.) for i, n in enumerate((79, 83, 86, 83))]; cheer(44.9, 1.3, .14); feet(43.3, 46.3, 5.4, .06); scribble(43.4, 1.3, .05)
t = W(29) - .05; [M(taiko(0), a, .45) for a in (t, S_(29) + .72, S_(29) + 1.40, S_(29) + 2.08)]; [F('hit_05', a, .2, .8, 0, .3) for a in (t, S_(29) + .72, S_(29) + 1.40, S_(29) + 2.08)]; P((40, 52, 59, 64), t, 2.95, .18, 1100, .05, .3); [M(bell(n), a, .20, 0, 1.) for n, a in ((59, t), (62, S_(29) + .72), (66, S_(29) + 1.40), (67, S_(29) + 2.08))]; feet(t, 49.3, g=.07); q = tt(2.9); X(bp(noise(2.9), 2000, 6000) * (rng.random(len(q)) > .9993).astype(float) * 6, t, .25)
# --- she can't stop
t = W(30) - .05; drive(t, 52.4, 156, ('Emr', 'Cr', 'Amr', 'B7'), .72); feet(t, 52.4, 6.2, .08); rainy(t, 1.4, .045); thunder(t + .1, .14); t = W(31) - .05; whoosh(t + .3, .3, .25); M(bell(79), t, .14, 0, .9); t = W(32) - .05; night(t, 52.5, .08); [M(heart(), a, .7) for a in (50.2, 50.8, 51.4, 52.0)]
t = W(33) - .05; white(t, 5.0, .08); P((40, 52, 59, 64), t, 4.4, .15, 900, .5, .5); M(bell(88), t + .3, .16, .2, 1.); M(bell(83), W(34), .14, .2, 1.); feet(t, 56.9, 5.6, .07); [M(heart(), a, .6) for a in (53.2, 54.1, 55.0, 55.8, 56.5)]; trem((59, 64, 67), 54.6, 56.9, .10, .5); M(riser(2.2, 7000), 54.7, .28)
t = W(36) - .05; M(boom(1.8, 30, 80), t, .5); t = W(37) - .05; drive(t, 59.45, 156, ('Emr', 'B7'), 1.1); feet(t, 59.45, 6.2, .1); feet(t + .08, 59.45, 6.0, .08); brass((52, 59, 64, 68), t, 1., .28); M(crash(1.2), t, .1)
t = E_(37) + .35; M(boom(2.6, 28, 90), t, .6); M(braam(28, 1.9), t, .22); M(crash(1.6), t, .1); feet(t, DUR - .1, 6.2, .10); feet(t + .08, DUR - .1, 6.2, .08); M(bell(52), DUR - 1.45, .2, 0, 1.)
if __name__ == '__main__':
    master([(S_(10), E_(11) + .05), (S_(23), E_(24) + .05)], [(W(18) + 1.0, W(19) - .1, .5), (E_(20) + .1, W(21) - .1, .35)],
           [('hook', 0, 3.8), ('white', 3.9, 6.7), ('read', 6.8, 11), ('draws', 11.1, 14.9), ('pencil', 15, 17.7), ('oli', 17.8, 23.1), ('sea', 23.2, 26.8), ('trip', 26.9, 29.6), ('hand', 29.9, 33.5), ('back', 33.7, 36.5), ('oli2', 36.6, 39.9), ('same', 40, 46.3), ('old', 46.4, 49.3), ('stop', 49.4, 52.4), ('light', 52.5, 57.6), ('him', 57.7, 59.4), ('end', 59.5, 61)])
