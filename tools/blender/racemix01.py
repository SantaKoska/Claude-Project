# THE HUNDRED-YEAR RACE, Part 1: score, sound design and master -> build/race1/mix.wav.   python3 tools/blender/racemix01.py
import os, sys; os.environ['SER'] = 'race'; os.environ['EP'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from race_sound import *
# --- she runs straight at us
M(boom(2.2, 30, 90), 0, .5); drive(0, 3.3, 150, ('Emr', 'Cr'), 1.); feet(.05, 3.3); fire(0, 3.3); wind(0, 3.4, .10); brass((52, 59, 64), .0, .9, .22); M(riser(1.2, 8000), 2.1, .25)
t = W(1) - .05; whoosh(t, .5, .35); M(crash(1.6), t + .35, .10); M(heart(), t + .2, .8); M(heart(), t + .75, .7); erase(t + .5, .7, .2); M(bell(40), t + .9, .3, 0, 1.)
# --- that morning
t = E_(1) + .12; P((43, 55, 59, 62, 67), t, 1.2, .2, 1400, .15, .3); M(bell(83), t + .1, .12, 0, 1.); bed('birds', t, 11, .05) if os.path.exists(os.path.join(ROOT, 'assets', 'sfx_cc0', 'birds.ogg')) else None
t = W(2) - .05; drive(t, 11.0, 150, ('Gr', 'Emr', 'Cr', 'D'), .85, fun=True); race(t, 60 / 150, bell, .13, 0, 12); feet(t, 11.0, g=.07); [whoosh(W(i) - .15, .28, .22) for i in (3, 4, 5, 6)]; [M(taiko(0), W(i) - .05, .3) for i in (3, 4, 5, 6)]; brass((62, 66, 69), W(6) + .2, .6, .2)
# --- the words in the metal
t = W(7) - .05; P((40, 52, 55, 59), t, 3.3, .17, 900, .2, .4); fire(t, 3.3, .08); [F('metal_hit_01', a, .05, 2.6 + .2 * i, 0, .5, 0, .2) for i, a in enumerate((11.3, 12.0, 12.9, 13.6))]; pn(((64, 11.2), (67, 11.7), (71, 12.3), (70, 13.0), (67, 13.6)), .15); trem((64, 67, 71), 12.8, 14.3, .07, .5); feet(t, 14.3, g=.05)
# --- twelve today
t = 14.46; P((43, 55, 62, 67, 71), t, 3.2, .16, 1400, .3, .4); tiptoe(t + .1, 17.9, 118, (67, 0, 71, 74, 71, 0, 67, 0), .13, (43, 43, 40, 38)); [M(bell(n), 16.75 + i * .22, .15, 0, .9) for i, n in enumerate((67, 67, 69, 67))]; feet(16.6, 18, 5, .05)
# --- left hand!
t = 18.0; drive(t, 23.2, 150, ('Emr', 'D', 'Cr', 'B7'), 1.); feet(t, 24.5, g=.10); feet(t + .09, 23.3, g=.07); fire(t, 5.2, .05); brass((59, 64, 67), t, .5, .2); sparkle(18.85, .16); sparkle(19.3, .14); sparkle(19.75, .12); F('metal_hit_01', 18.86, .18, 1.5, 0, .4); M(crash(1.1), 20.72, .07); [M(heart(), a, .5) for a in (20.9, 21.6)]
t = 23.15; P((40, 52, 59, 64, 67), t, 1.5, .2, 1100, .05, .4); pn(((71, t + .2), (69, t + .6), (67, t + 1.0)), .18); wind(t, 1.5, .07)
# --- corn, storm, wedding
t = W(17) - .05; drive(t, 28.4, 156, ('Gr', 'Cr', 'Emr', 'D'), 1.05); feet(t, 29.3, 6.); race(t, 60 / 156, brass_ if 0 else bell, .15, 0, 9); whoosh(t, .3, .3); M(crash(1.2), t, .08)
t = W(18) - .05; whoosh(t - .1, .3, .3); wash(t, .85, .24, 1500, 7000); [crunch(t + i * .09, .10) for i in range(8)]
t = W(19) - .05; rainy(t, .9, .16); thunder(t + .18, .6); thunder(t + .36, .3); wind(t, .9, .16)
t = W(20) - .05; whoosh(t, .3, .25); [M(bell(n), t + .05 + i * .1, .18, (-.4, .4)[i % 2], 1.) for i, n in enumerate((79, 83, 86, 83, 79, 86, 91, 86))]; F('giggle', t + .55, .06, 1.1); [pop(t + .3 + i * .09, .10) for i in range(4)]
t = W(21) - .05; M(pizz(55), t, .3); boing(t + .55, .14); [M(pizz(n), t + .62 + i * .1, .2) for i, n in enumerate((67, 64, 60))]
# --- a town that is already cheering
t = W(22) - .05; whoosh(t - .1, .3, .3); M(crash(1.6), t, .10); drive(t, 38.3, 150, ('Gr', 'Cr', 'D', 'Gr'), 1., fun=True); cheer(t, 4.2, .30); cheer(33.5, 4.7, .26); feet(t, 38.3, g=.06); brass((62, 67, 71, 74), t, .8, .24); race(t + .05, 60 / 150, bell, .14, 0, 14); [drums_(W(23) - .05 + i * .46, .3) for i in range(5)]
[pop(a, .16) for a in (31.9, 32.1, 32.3)]; M(bell(86), W(25), .2, 0, .9); M(bell(91), W(25) + .12, .17, 0, .9); M(taiko(0), W(26), .4); M(taiko(0), W(27), .4); [M(heart(), a, .5) for a in (33.9, 34.7)]
X(bp(noise(.05), 800, 4200) * np.exp(-tt(.05) * 60), 35.54, .5, -.3, .3); sparkle(35.55, .12); F('giggle', 37.2, .07, .9)
# --- the lace
t = W(30) - .05; drive(t, 39.8, 132, ('Emr',), .6, drums=False); [F('hit_05', t + .12 + i * .3, .06, 2.6, .1, .1, 0, .1) for i in range(5)]; feet(t, 39.8, 5., .09); cheer(t, 2.0, .15)
t = W(31) - .05; P((40, 52, 55, 59), t, 2., .17, 800, .2, .5); feet(t, 41.6, 3.4, .09); q = tt(1.9); X(lp(noise(1.9), 420) * (1 - q / 1.9) ** 1.5 * 2, t, .07); erase(40.5, 1.2, .14); tick(t, 41.7, .6, .08)
t = W(33) - .05; white(t, 5.6, .10); [drums_(t + .0 + i * .42, .22 - .07 * i, 3 - i, .15) for i in range(3)]; P((45, 52, 57, 60), t + .2, 5.4, .13, 700, .5, .6); pn(((72, t + .4), (71, t + 1.0), (64, W(34) + .7), (69, W(35) + .95), (67, W(36) + .1), (64, W(36) + .9), (63, W(37) + .6)), .16); [M(heart(), a, .6) for a in (43.3, 44.2, 45.1, 46.0, 46.8)]; trem((64, 67, 71), 46.2, 47.4, .09, .5); erase(46.4, 1.0, .16)
# --- alone at night
t = W(38) - .05; M(crash(1.2), t, .09); drive(t, 49.4, 150, ('Emr', 'Cr'), .95); feet(t, 54.5, 5.8, .09); whoosh(t, .35, .3); fire(t, 7, .06)
t = W(40) - .05; night(t - .9, 54.5, .05); drive(t, 52.5, 150, ('Cr', 'Gr'), .35, drums=False); P((48, 55, 60, 64, 67), t, 3., .19, 1300, .4, .5); tune(((67, 1), (69, .5), (71, 1.5), (74, 1.5), (76, 1.5), (74, 2)), t + .1, .40, piano, .2); choir((60, 64, 67), t + .2, 2.7, .26, .5)
t = W(41) - .05; P((45, 52, 57, 60), t, 2., .14, 800, .2, .3); [M(heart(), a, g) for a, g in ((52.7, .5), (53.3, .6), (53.85, .7), (54.3, .8))]; tick(t, 54.5, .25, .06); M(riser(1.9, 6000), 52.6, .3)
# --- so I looked back
t = W(43) - .05; whoosh(t, 1.1, .35, 200, 1800); M(boom(2.6, 28, 90), t, .5); trem((59, 64, 68), t, t + 1.3, .12, .6); erase(t + .5, 1.3, .3); M(crash(2.), t + 1.0, .07)
t = W(44) - .05; white(t, DUR - t, .13); M(boom(2.8, 28, 70), t, .45); [M(bell(n), W(i) - .03, .2, 0, 1.) for n, i in ((64, 44), (62, 45), (59, 46))]; [M(heart(), a, .6) for a in (57.0, 58.1, 59.2)]
t = W(47) - .05; P((40, 52, 59, 64), t, 2.7, .17, 700, .2, 1.); pn(((67, t), (69, t + .4), (71, t + .6), (74, t + 1.2)), .2); M(boom(2.4, 30, 60), 61.08, .5); M(bell(52), 61.08, .22, 0, 1.)
if __name__ == '__main__':
    master([(S_(11), E_(14) + .05), (S_(16), E_(16) + .05), (S_(26), E_(27) + .05)], [(E_(1) + .0, E_(1) + .12, .4), (56.1, 56.45, .35)],
           [('hook', 0, 4.2), ('gens', 5.2, 11), ('torch', 11, 14.4), ('twelve', 14.5, 17.9), ('hand', 18, 23.1), ('go', 24.5, 29.1), ('town', 29.3, 35), ('nice', 35.1, 38), ('lace', 38.3, 41.3), ('quiet', 41.7, 47.2), ('night', 47.5, 52.3), ('wave', 52.5, 54.3), ('look', 54.5, 56), ('white', 56.5, 60.6), ('end', 60.7, 62.5)])
