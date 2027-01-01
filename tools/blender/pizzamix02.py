# IF I'M LATE, I'M THE PIZZA, Part 2: score, sound design and master -> build/pizza2/mix.wav.   python3 tools/blender/pizzamix02.py
import os, sys; os.environ['SER'] = 'pizza'; os.environ['EP'] = '2'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pizza_sound import *
# --- in one minute this monster is going to eat me
M(boom(2.4, 30, 100), 0, .6); grow(.02, 1.5, .45, .6); brass((33, 45, 52, 57), .02, .9, .3); countd(.1, T(2), .5, .12); low(0, T(1), 33, .2); M(mand(69), T(1) + .1, .2); M(mand(76), T(1) + .25, .2)
# --- he is a mountain with a mouth
t = T(2); taran(t, T(6), 126, ('am', 'E7', 'dm', 'E7'), .85, mel=False); [stampf(t + i * .95, .55) for i in range(3)]; brass((45, 52, 57), t, .7, .25); wind(T(3), T(4) - T(3), .10); [splat(T(4) + .1 + i * .16, .22) for i in range(8)]; [pop(T(5) + .05 + i * .1, .14) for i in range(6)]; tarm(T(4), .145, .15, 0, T(6))
# --- you're early
t = T(6); grow(t, .5, .2, .6); countd(t, T(10), .5, .11); low(t, T(10) - t, 33, .15); M(pizz(64), T(7), .25); M(pizz(69), T(8), .25); M(heart(), T(9) + .3, .5); tuba(33, T(9) + .1, .4, .3); tuba(32, T(9) + .8, .4, .3)
t = T(10); [(M(taiko(0), T(i), .5 + .1 * k), bip(T(i), 88 + k, .2), M(heart(), T(i) + .3, .6)) for k, i in enumerate((10, 11, 12))]; M(riser(max(.8, T(13) - t), 7000), t, .25); M(bell(81), T(13), .1); boing(T(13) + .1, .15); beep(E_(14) - .1, (88, 88, 88), .12, .10)
t = T(15); M(crash(1.0), t, .08); grow(t - .05, 1., .42, .55); brass((33, 45, 51), t, .8, .3); gulp_(E_(15) + .05, 1.); whoosh(E_(15) + .1, 1.0, .5, 200, 2200); M(boom(2.4, 26, 90), E_(15) + .15, .55)
# --- it was dark. It smelled of cheese
t = T(16); belly(t, T(19) - t, .2); low(t, T(18) - t, 33, .12); [drip(t + .2 + i * .5, .18) for i in range(4)]; [M(mand(n), T(17) + .1 + i * .3, .13) for i, n in enumerate((64, 68, 69))]; click(E_(18) - .08, .8)
# --- there was a street in there
t = E_(18) - .05; P((45, 57, 61, 64, 69, 73), t, 1.4, .2, 2600, .05, .5); choir((61, 64, 69, 73), t + .05, 1.5, .4, .1); M(crash(1.6), t, .08); sparkle(t + .1, .14)
t = T(19); taran(t, T(28), 132, ('Am_', 'E7', 'Am_', 'dm'), .95); sparkle(T(20), .16); M(bell(88), T(21) + .05, .2); M(bell(93), T(21) + .2, .15); moped(T(22), T(23) - T(22), .12, 50, 80); honk(T(22) + .2, .2); cheer(T(23), T(26) - T(23), .15); [pop(T(i) + .1, .16) for i in (24, 25)]; boing(T(26) + .3, .14); F('giggle', T(27) + .9, .05, .9); M(pizz(57), E_(27), .25)
# --- second floor. The bell
t = T(28); tiptoe(t, T(29) + .2, 120, (69, 0, 71, 72, 74, 0, 76, 0), .13, (33, 33, 28, 28)); [step(t + i * .22, .2) for i in range(5)]; door_bell(E_(29) - .15, .36); M(heart(), E_(29) + .3, .7)
t = T(30); low(t, T(31) - t, 33, .09); pn(((69, t + .2), (71, t + .9), (72, t + 1.5), (71, E_(30) - .2)), .17); creak(E_(30) - .1, .6, .12); M(heart(), T(31), .7); M(heart(), T(32), .7)
t = T(33); P((45, 57, 61, 64, 69), t, T(35) - t, .18, 1500, .5, .5); choir((61, 64, 69), t + .1, T(34) - t, .28, .4); tarm(t + .1, .17, .15, 0, T(35))
# --- there is no way out
t = T(35); low(t, T(37) - t, 32, .18); M(boom(1.8, 28, 50), t, .3); [X(np.sin(2 * np.pi * 300 * tt(.1)) * np.exp(-tt(.1) * 40), T(36) + .2 + i * .25, .2, 0, .4) for i in range(4)]
t = T(37); belly(t, T(40) - t, .22); [stampf(T(37) + .5 + i * .62, .3 + .05 * i) for i in range(int((T(40) - T(37) - .5) / .62))]; trem((57, 60, 64), T(38), T(40), .09, .5)
t = T(40); drive(t, DUR - 1.45, 150, ('am', 'E7'), .8, drums=True); stampf(t, .6); [splat(T(41) + i * .1, .2) for i in range(6)]; brass((45, 51, 57), T(41), .6, .22); lava(T(40), DUR - 1.45 - T(40), .10)
t = T(42); M(heart(), t + .2, .7); M(heart(), E_(42), .8); t = T(43); M(boom(2., 28, 80), t, .6); M(crash(1.4), t, .1); M(riser(max(.8, DUR - 1.45 - t - .2), 8000), t + .1, .4); grow(t + .3, 1.3, .4, .6); cheer(t + .3, 1.2, .2)
t = DUR - 1.45; M(boom(2.4, 28, 80), t, .6); door_bell(t + .02, .3); brass((33, 45, 52), t, .9, .25); splat(t, .5)
if __name__ == '__main__':
    master([(S_(6), E_(6)), (S_(15), E_(15) + .05), (S_(27), E_(27) + .05)], [(E_(12) + .02, T(13), .5), (E_(15) + 1.3, T(16) + .05, .4)], [('hook', 0, T(2)), ('big', T(2), T(6)), ('early', T(6), T(10)), ('count', T(10), T(15)), ('dark', T(15), T(18)), ('street', T(19), T(28)), ('bell', T(28), T(33)), ('dad', T(33), T(37)), ('noise', T(37), T(40)), ('wave', T(40), DUR - 1.5)])
