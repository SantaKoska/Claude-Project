# IF I'M LATE, I'M THE PIZZA, Part 1: score, sound design and master -> build/pizza1/mix.wav.   python3 tools/blender/pizzamix01.py
import os, sys; os.environ['SER'] = 'pizza'; os.environ['EP'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pizza_sound import *
# --- a monster ate my dad. Tonight, my dad ordered a pizza
M(boom(2.2, 30, 90), 0, .55); grow(.02, 1.3, .34, .75); stampf(.35, .5); low(0, T(1), 33, .2); brass((45, 52, 57), .05, .7, .24); gulp_(E_(0) - .25, .6)
t = T(1); M(crash(.9), t, .05); tarm(t + .05, .13, .17, 0, E_(1) - .5); paper_ = X(bp(noise(.3), 1500, 8000) * np.sin(np.pi * tt(.3) / .3), t + .1, .14); M(bell(81), E_(1) - .35, .24, 0, 1.); M(boom(1.8, 30, 60), E_(1) - .35, .35); M(heart(), E_(1) + .02, .7)
# --- I deliver pizza to monsters
t = T(2); taran(t, T(7), 140, ('am', 'E7', 'am', 'dm'), 1.); moped(t, T(3) - t, .13); honk(t + .5, .14); countd(T(3), T(4), .25, .10); M(bell(88), E_(3) - .1, .16)
t = T(4); stampf(t, .5); grow(t + .25, 1.0, .25, 1.1); M(crash(.8), E_(4) - .2, .06); t = T(5); F('hit_05', t, .25, 1.5); stampf(T(6) + .1, .4); X(bp(noise(.25), 1500, 8000) * np.sin(np.pi * tt(.25) / .25), t + .2, .16)
# --- my dad was late. Once
t = T(7); low(t, T(9) - t, 33, .17); M(mand(69), t, .18); M(mand(68), t + .35, .16); M(mand(64), t + .7, .16); gulp_(E_(8) + .02, .5); M(boom(2., 28, 60), T(8), .45)
t = T(9); taran(t, T(21), 152, ('am', 'E7', 'am', 'E7', 'dm', 'am', 'E7', 'am'), 1.05); moped(t, T(10) - t + .2, .14)
# --- the volcano, the sea, the giant
[bip(T(i) + .02, 88, .16) for i in (10, 14, 17)]; t = T(11); lava(t, T(14) - t, .18); M(boom(1.6, 32, 60), t, .35); grow(T(12) + .1, .9, .18, 1.3); X(bp(noise(.5), 700, 4000) * np.exp(-tt(.5) * 6), T(13), .2); boing(E_(13) - .1, .10)
t = T(15); bubbles(t, T(17) - t, .16); X(lp(noise(.5), 700) * np.exp(-tt(.5) * 7) * 2, t, .25); [pop(T(16) + .1 + i * .11, .15) for i in range(8)]; [M(bell(81 + (0, 3, 5, 8)[i % 4]), T(16) + .15 + i * .11, .08, (-.5, .5)[i % 2], .6) for i in range(8)]
t = T(18); [snore(t + .1 + i * 1.3, .20, .9) for i in range(2)]; tiptoe(T(19), E_(19), 128, (69, 0, 68, 69, 71, 0, 64, 0), .13, (33, 33, 28, 28)); door_bell(E_(19) + .02, .34); M(crash(1.), E_(19) + .05, .05)
t = T(20); grow(t - .05, 1.2, .5, .7); stampf(t, .9); stampf(t + .42, .9); stampf(t + .84, .9); [step(t + i * .11, .2, (-.3, .3)[i % 2]) for i in range(8)]; whoosh(t, .5, .35)
# --- the last order
t = T(21); M(boom(2., 30, 70), t, .35); ticks_ = tick(t, T(23), .5, .10); low(t, T(23) - t, 33, .16); X(bp(noise(.5), 2500, 9000) * (.5 + .5 * np.sin(2 * np.pi * 24 * tt(.5))), t + .2, .12); [drip(T(22) + .1 + i * .28, .22) for i in range(4)]
t = T(23); stampf(t, .5); F('hit_05', t, .25, 1.4); brass((57, 63), t, .35, .2); tuba(45, T(24), .25, .3); tuba(40, T(25), .25, .3); tuba(44, T(25) + .35, .4, .3); splat(T(24) + .2, .25)
# --- one small pizza. No onions
t = T(26); low(t, T(30) - t, 33, .10); pn(((69, t + .1), (72, t + .5), (71, T(27)), (68, T(27) + .4), (69, T(28)), (64, E_(28) - .1)), .18); [drip(t + .3 + i * .9, .14) for i in range(5)]; M(heart(), E_(27), .6); M(heart(), E_(28), .7)
t = T(29); P((45, 57, 60, 64, 69), t, T(30) - t, .17, 1600, .3, .4); M(riser(max(.6, T(30) - t), 5000), t, .2); tarm(t + .1, .16, .14, 0, T(30))
# --- address: the Big One. Stomach. Second floor
t = T(30); bip(t, 88, .16); stampf(T(31), .8); grow(T(31) + .1, 1.3, .40, .6); brass((33, 45, 52), T(31), .8, .3); belly(T(32), T(34) - T(32), .2); gulp_(T(32) + .2, .4); boing(E_(33) - .1, .16); M(mand(76), E_(33) + .05, .16)
# --- for the first time in my life
t = T(34); low(t, T(35) - t, 33, .15); M(heart(), t + .2, .6); M(heart(), t + 1.0, .7); gulp_(E_(34) - .2, .45)
t = T(35); taran(t, DUR - 1.45, 120, ('am', 'E7', 'dm', 'am'), .75, mel=False); tarm(t + .1, 60 / 120 / 3, .16, 0, E_(35)); moped(t, 1.4, .12, 110, 60, False); honk(t + 1.2, .08, .1); countd(t + 1.5, DUR - 1.45, .25, .13); M(riser(max(1., DUR - 1.45 - t - 1.5), 7000), t + 1.5, .28)
t = DUR - 1.45; M(boom(2.4, 28, 80), t, .6); door_bell(t + .02, .3); brass((33, 45, 52), t, .9, .25); grow(t + .15, 1.1, .3, .65)
if __name__ == '__main__':
    master([(S_(12), E_(12)), (S_(20), E_(20) + .05), (S_(23), E_(25) + .05)], [(E_(0) + .0, T(1), .45), (E_(8) + .3, T(9), .4)], [('hook', 0, T(2)), ('deliver', T(2), T(7)), ('dad', T(7), T(9)), ('volcano', T(10), T(14)), ('sea', T(14), T(17)), ('giant', T(17), T(21)), ('wet', T(21), T(26)), ('onions', T(26), T(30)), ('big', T(30), T(34)), ('late', T(34), DUR - 1.5)])
