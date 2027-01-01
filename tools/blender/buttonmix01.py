# DON'T PRESS IT, Part 1: score, sound design and master -> build/button1/mix.wav.   python3 tools/blender/buttonmix01.py
import os, sys; os.environ['SER'] = 'button'; os.environ['EP'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from button_sound import *
W = lambda i, k: L[i]['words'][k][1]; PIZ = (72, 0, 76, 74, 72, 0, 67, 0, 69, 0, 72, 71, 67, 0, 69, 71); CB = (36, 36, 33, 31)
# --- the button, the rule
M(boom(1.6, 32, 90), 0, .5); M(bell(79), 0, .16, 0, .9); tiptoe(.0, 2.25, 116, (60, 0, 63, 62, 60, 0, 55, 0), .17, (36, 36, 32, 31)); t = W(0, 4); pop(t, .25); M(bell(84), t, .16, 0, 1.); M(bell(91), t + .07, .12, 0, 1.); M(riser(1.2, 6000), 1.1, .12); bed('crickets', 0, 4., .012, 1.6)
q = tt(.55); X(bp(noise(.55), 2600, 9000) * np.sin(np.pi * q / .55) ** .8, 2.50, .10); M(piano(48), W(1, 2), .22, 0, .9); M(piano(51), W(1, 2), .16, 0, .9); tiptoe(2.34, 4.0, 116, (60, 0, 63, 62, 60, 0, 55, 0), .12, (36, 36, 32, 31))
# --- he fell asleep: the lullaby stops in the middle
[M(piano(n), a, .15, 0, .9) for n, a in ((76, 4.08), (72, 4.30), (74, 4.52), (67, 4.74), (69, 4.96))]; P((41, 53, 57, 60), 4.04, 1.1, .12, 900, .2, .1); snore(4.25, .13); P((38, 50, 53, 57), 5.12, 1.25, .10, 600, .1, .5); wind(5.12, 1.25, .10); M(piano(62), 5.5, .12, 0, 1.)
# --- the detective
tiptoe(6.42, 7.66, 126, PIZ, .17, CB); whoosh(6.40, .3, .18); M(bell(88), 6.72, .13, 0, .9); M(bell(95), 6.78, .10, 0, .9)
t = 7.67; drive(t, 9.98, 122, ('Cb', 'F6'), .62, fun=True); beep(W(4, 5), (79, 84, 79, 86, 84, 91), .06, .07); pop(W(4, 5), .2); paper(7.7, .25, .12)
# --- proof 1: night
stamp(10.0, .8); night(10.0, 14.12, .05); star(10.25, .36, bell, .10, 0, 9); P((48, 55, 60, 64), 10.05, 3.5, .13, 1100, .2, .2); snore(10.9, .13); snore(12.1, .13); snore(12.95, .13); tick(12.04, 13.62, .11, .10); M(riser(1.4, 5000), 12.2, .08)
M(bell(84), 13.72, .14, 0, .9); M(pizz(60), 13.72, .2); t = 14.12; [M(bell(n), t + i * .05, .13, 0, .8) for i, n in enumerate((79, 84, 88))]; P((48, 55, 64, 67), t, 1.1, .15, 2600, .01, .2); M(pizz(48), t, .2)
# --- proof 2: he leaks
stamp(15.25, .8); t = 15.55; splat(t, .5); X(lp(noise(.1), 800) * np.exp(-tt(.1) * 30) * 2, t, .35); q = tt(.3); X(np.sin(2 * np.pi * np.cumsum(1500 - 3000 * q) / SR) * np.sin(np.pi * q / .3), 15.27, .05)
splash(16.08, 3.8, .10); tiptoe(16.08, 17.0, 122, PIZ, .14, CB); drive(17.0, 19.88, 140, ('Am', 'F6', 'G', 'Cb'), .7, fun=True); [M(taiko(1), a, .5) for a in (17.05, 17.62, 18.9, 19.14)]; brass((57, 64, 69), 18.9, .6, .2)
[drip(a, .30, p) for a, p in ((19.98, 0), (20.36, .2), (20.72, -.2))]; M(pizz(72), 20.36, .16); M(pizz(67), 20.54, .16)
# --- proof 3: fill him up
stamp(20.96, .8); t = 21.13; F('glass', t, .10, .55, 0, .2, 0, .25); X(lp(noise(.1), 1200) * np.exp(-tt(.1) * 34) * 2, t, .5); slurp(21.9, .82, .26); tiptoe(21.3, 22.85, 122, PIZ, .14, CB)
drive(22.88, 24.40, 132, ('F6', 'G'), .8, fun=True); [M(pizz(n), a, .25, 0, .5) for n, a in ((72, 22.92), (76, 23.18), (79, 23.48))]; F('dog_growl', 23.75, .05, 2.1, -.2, .1, .0, .6)
# --- upgrades: three chords going up, then one note that does not move
tiptoe(24.45, 26.25, 122, PIZ, .15, CB); [X(bp(noise(.16), 2200, 6000) * np.sin(np.pi * tt(.16) / .16), 25.35 + i * .2, .07) for i in range(3)]; M(riser(.7, 7000), 25.58, .16)
level(26.29, 72); level(26.92, 74); level(27.58, 77, .18)
[(M(bell(72), 28.52 + i * .30, .16, 0, .6), M(pizz(60), 28.52 + i * .30, .22, 0, .3)) for i in range(5)]
# --- the best robot in the world
drive(30.29, 32.32, 126, ('F6', 'G'), .95, fun=True); tune(((79, .5), (81, .5), (84, 1), (83, .5), (81, .5), (79, 1)), 30.31, 60 / 126, bell, .13); brass((60, 65, 69), 30.29, .8, .2); whoosh(30.3, 1.2, .12); F('giggle', 30.9, .10, 1.2, 0, .2, .2, 1.2); [step(30.36 + i * .27, .22, 0) for i in range(7)]
# --- the roof: the star tune, a click, a warm light
t = 32.33; night(t, 38.2, .05); P((48, 55, 64, 67, 71), t, 2.1, .16, 1500, .5, .4); star(t + .05, .44, piano, .17, 0, 5); click(34.24, .7); warm(34.27, 2.2, .20); M(boom(1.4, 34, 40), 34.27, .22); star(34.72, .40, bell, .11, 12, 4); [M(bell(n), 35.05 + i * .11, .05, (-.6, .6, 0)[i % 3], 1.) for i, n in enumerate((96, 91, 98, 95, 100, 96, 103))]
# --- brand new
t = 36.25; whoosh(t, .35, .24); [M(bell(n), t + .02 + i * .045, .10, 0, .8) for i, n in enumerate((72, 76, 79, 84, 88, 91, 96))]; drive(t + .1, 38.22, 126, ('Cb', 'F6'), .8, fun=True); [step(a, .25) for a in (37.02, 37.63)]; X(lp(noise(.5), 700) * np.sin(np.pi * tt(.5) / .5), 37.5, .05)
# --- Tuesday
tiptoe(38.25, 39.48, 112, PIZ, .16, CB); M(bell(67), W(24, 2), .16, 0, .9); paper(38.3, .25, .1); [pop(a, .10) for a in (38.55, 38.95)]; M(piano(55), 39.55, .2, 0, .9); M(piano(54), W(25, 3), .22, 0, .9); P((35, 42, 54, 57), 39.52, 1.0, .14, 700, .1, .05)
for a in (40.56, 41.66): M(taiko(0), a, .7); M(crash(.8), a, .07); brass((45, 52, 57), a, .5, .24)
drive(40.56, 42.78, 150, ('Am', 'Am'), .6, st=True); whoosh(41.66, .3, .28)
# --- the ear
t = 42.79; F('giggle', t + .02, .16, .92, 0, .15, .2, 1.1); drive(t, 44.0, 132, ('F6', 'G'), .6, fun=True); t = W(28, 6) - .02; pop(t, .5); boing(t, .32); [F('metal_hit_01', t + a, g, 2.6, .5, .2, 0, .12) for a, g in ((.36, .10), (.52, .06))]; [X(bp(noise(.11), 1800, 5200) * np.sin(np.pi * tt(.11) / .11) * (.6 + .4 * np.sin(2 * np.pi * 90 * tt(.11))), 44.55 + i * .15, .14) for i in range(4)]; click(45.12, .4); M(pizz(72), 45.12, .2)
# --- the dare
t = 45.30; [X(lp(noise(.14), 500) * np.exp(-tt(.14) * 22) * 2, a, .5) for a in (45.34, 45.62)]; P((33, 45, 52), t, 2.9, .17, 520, .1, .2); whoosh(45.95, .5, .22); [M(taiko(1), 45.96 + i * .25, .32 + .03 * i) for i in range(9)]; q = tt(1.2); X(np.sin(2 * np.pi * 98 * q) * (.6 + .4 * np.sin(2 * np.pi * 6 * q)) * np.sin(np.pi * q / 1.2), 47.0, .10); M(braam(33, 1.2), 47.02, .18, 0, .4)
[M(heart(), 48.2 + i * .62, .8) for i in range(5)]; P((33, 40, 56, 57), 48.17, 3.4, .13, 800, .3, .05, 1.); tick(48.2, 51.5, .31, .07); trem((57, 60, 64), 49.3, 51.5, .10, .5); M(riser(2.2, 8000), 49.4, .30)
t = W(35, 2) + .02; click(t, 1.2); X(np.sin(2 * np.pi * np.cumsum(180 * np.exp(-tt(.3) * 14)) / SR) * np.exp(-tt(.3) * 12), t, .7); M(bell(60), t + .02, .18, 0, 1.); tvdown(t + .52, .42)
# --- black, then the same room
P((45, 52), 54.75, 3.0, .09, 420, .6, .6); M(piano(64), 55.5, .10, 0, 1.); M(piano(60), 56.5, .10, 0, 1.); wind(54.75, 3.8, .07); [M(heart(), 56.5 + i * .7, .35) for i in range(2)]
t = DUR - .15 - 1.40; M(boom(2.6, 26, 90), t, .9); [M(piano(n), t + i * .30, .18, 0, 1.) for i, n in enumerate((67, 72, 74, 76))]; P((45, 52, 57, 60), t, 1.4, .15, 900, .05, .3)
if __name__ == '__main__':
    master([(S_(36), E_(36) + .05), (S_(38), E_(38) + .05)], [(51.2, 51.58, .45), (52.95, 54.70, .30)],
           [('hook', 0, 2.3), ('rule', 2.4, 4.0), ('sleep', 4.1, 6.3), ('robot', 6.5, 9.9), ('night', 10, 13.6), ('leak', 15.3, 20.8), ('fill', 21, 24.3), ('up', 24.4, 28.3), ('ages', 28.4, 30.2), ('best', 30.3, 32.3), ('roof', 32.4, 36.2), ('new', 36.3, 38.2), ('tue', 38.3, 42.7), ('ear', 42.8, 45.2), ('dare', 45.3, 51.5), ('off', 51.6, 53), ('dark', 54.8, 57.6), ('end', 57.7, 59)])
