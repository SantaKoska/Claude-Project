# THE QUEUE, Part 3: score, sound design and master -> build/line3/mix.wav.   python3 tools/blender/linemix03.py
import os, sys; os.environ['SER'] = 'line'; os.environ['EP'] = '3'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from line_sound import *
_m = lambda i, k: S_(i) + k * (E_(i) - S_(i))
# --- ten thousand people have waited a hundred years. I just found out what for
M(boom(2.2, 28, 90), 0, .5); march(0, T(1), 132, lv=1.1, voices=2); onestep(.1, .35); t = T(1); M(riser(max(.7, T(2) - t), 7000), t, .28); low_(t, T(2) - t, 28, .15); M(heart(), t + .3, .7); M(heart(), E_(1), .8)
# --- I only stopped to tie my shoe
t = T(2); M(crash(.7), t, .05); lace(t + .3, .2); M(pizz(67), E_(2) - .1, .25); boing(E_(2), .10); march(T(3), T(5), 120, ('Gq', 'Eq'), .6, 1, drums=False); [onestep(x, .2) for x in (T(3) + .3, T(4) + .3, T(4) + .7, T(4) + 1.0)]
t = T(5); M(pizz(62), t, .25); M(pizz(66), E_(5) - .1, .25); tiptoe(T(6), T(9), 132, (67, 0, 66, 67, 69, 0, 62, 0), .14, (31, 31, 38, 38)); M(taiko(0), T(6), .4); pea(T(8) + .3, .3, .14); stamp(E_(8) - .1, .3)
t = T(9); low_(t, T(10) - t, 28, .12); M(pizz(55), T(10) + .05, .3); M(pizz(50), E_(10), .3); icevan(T(11) + .15, .10, 12); pad_(T(11), T(12) - T(11), 'Cq', .12, 1400); M(bell(91), E_(11) - .2, .2, 0, 1.)
# --- I told them. Nobody moved
t = T(12); drive(t, T(13), 156, ('Gq', 'Eq'), .9, fun=True); [step(t + i * .17, .24, (-.3, .3)[i % 2]) for i in range(int((_m(12, .6) - t) / .17))]; t = T(13); M(taiko(0), t, .6); M(taiko(0), T(14), .7); M(boom(1.6, 30, 60), T(14), .35); wind(E_(14), T(16) - E_(14), .14); F('cough_01', E_(15) - .1, .12); M(pizz(50), T(15) + .1, .25)
# --- sixty years, Bo
t = T(16); pad_(t, T(18) - t, 'Eq', .14, 760); tune(RND[:12], t + .1, .46, piano, .17); ticks_ = tick(t, T(18), .5, .05); M(heart(), E_(17), .6)
t = T(18); pad_(t, T(23) - t, 'Cq', .13, 1100, .6); rnd(T(19), T(23) - .1, .42, bell, .11); stretch(T(20) + .1, 79, .18); M(heart(), T(21) + .2, .5); M(heart(), E_(21), .5); choir((60, 64, 67), T(22), T(23) - T(22) + .2, .26, .4); rnd(T(21), T(23) - .1, .42, piano, .13, -12); t = T(23); pop(t + .3, .15); M(bell(83), E_(23), .18, 0, 1.)
# --- I just went out, stopped, and tied my shoe
t = T(24); meadow(t, T(29), .13); pad_(t, T(26) - t, 'Gq', .13, 1100); [crunch(T(25) + i * .42, .16) for i in range(4)]; lace(E_(25) - .6, .26); rnd(T(25), T(26), .5, piano, .15)
t = T(26); crunch(t + .1, .2); crunch(t + .5, .2); M(heart(), t + .6, .6); M(pizz(59), T(27), .2); t = T(28); P((43, 55, 59, 62, 67), t, T(29) - t + .2, .2, 2000, .15, .5); choir((59, 62, 67, 71), t, T(29) - t, .34, .2); M(bell(86), t + .1, .2, 0, 1.); sparkle(t + .1, .12)
# --- then everybody
t = T(29); rnd(t, T(30), .30, pizz, .22); [crunch(t + .2 + i * .15, .15) for i in range(4)]; t = T(30); M(boom(2.4, 30, 100), t, .5); M(crash(1.6), t, .12); march(t, T(33), 138, ('Gq', 'Dq', 'Eq', 'Cq'), 1.15, 3); cheer(t, 2.2, .26); brass((55, 59, 62, 67), t, .8, .28); choir((59, 62, 67, 71), t, 2.2, .4, .2); shuffle(t, 2.4, .14, 12); M(taiko(0), T(31), .4); M(taiko(0), T(32), .5); M(crash(1.2), E_(32) - .1, .10)
# --- and then we all went to get an ice cream
t = T(33); icevan(t, .14, 15); march(t, T(34), 132, ('Cq', 'Gq'), .8, 1); [pop(t + .5 + i * .2, .14) for i in range(5)]; cheer(t + .3, 1.2, .12); t = T(34); M(bell(83), t, .24, .1, .7); M(bell(88), t + .15, .16, .1, .7); tick(t, E_(34), .5, .05)
t = T(35); M(pizz(55), t, .3); M(pizz(54), t + .22, .3); M(pizz(50), t + .44, .35); [onestep(E_(35) + .05 + i * .28, .3) for i in range(3)]; t = E_(35) + .25; march(t, DUR - .5, 144, ('Gq', 'Dq', 'Gq'), 1., 2)
t = DUR - 1.1; M(boom(2., 30, 70), t, .4); brass((55, 59, 62, 67), t, .6, .22); M(bell(79), t, .22, 0, 1.); icevan(t + .1, .08, 5)
if __name__ == '__main__':
    master([(S_(7), E_(8)), (S_(13), E_(14) + .05)], [(E_(14) + .25, T(16), .55), (E_(27) + .05, T(28), .5)], [('hook', 0, T(2)), ('shoe', T(2), T(5)), ('why', T(5), T(9)), ('what', T(9), T(12)), ('told', T(12), T(16)), ('sixty', T(16), T(18)), ('gran', T(18), T(24)), ('grass', T(24), T(28)), ('all', T(28), T(33)), ('ice', T(33), T(35)), ('ohno', T(35), DUR - .6)])
