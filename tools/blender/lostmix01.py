# LOST AND FOUND, Part 1: score, sound design and master -> build/lost1/mix.wav.   python3 tools/blender/lostmix01.py   (all times come from the voices)
import os, sys; os.environ['SER'] = 'lost'; os.environ['EP'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lost_sound import *
# --- I work here. Somebody handed in me
ding(0, .34); waltz(.05, T(1), 152, ('Fw', 'Cw'), 1.); M(boom(1.8, 34, 70), 0, .25); sparkle(.35, .12)
t = T(1); white(t, E_(1) - t + .2, .05); deep(t, E_(1) - t + .2, 38, .18); M(heart(), E_(1) - .6, .6); M(bell(81), E_(1) - .15, .2, 0, 1.); paper(E_(1) - .25, .2, .16)
# --- the night train and the shelves
t = T(2); train_(t, E_(2) - t + .1, .12, True); whistle_(t + .15, .9, .08); waltz(t, T(10), 160, ('Fw', 'Dw', 'Bw', 'C7'), .75); lull(t + .1, 60 / 160, bell, .10, 6)
whoosh(T(3), .25, .3); [pop(T(3) + .1 + i * .07, .12) for i in range(5)]; [tack(T(4) + .05 + i * .11, .28) for i in range(6)]; boing(T(5) + .25, .13); M(pizz(64), T(5) + .9, .3); M(pizz(60), T(5) + 1.1, .3)
ding(T(6) + .1, .3); scribble(T(7), .8, .10); M(pizz(69), T(8), .2); stamp(E_(8) - .1, .7); M(bell(84), E_(8), .16, 0, .9)
# --- a knight, a king, a singer
t = T(9); drive(t, T(12), 132, ('Fw', 'Cw', 'Dw', 'Bw'), .65, drums=False, fun=True); F('metal_hit_01', t + .05, .16, 1.1); F('metal_hit_01', E_(9) - .15, .22, .8); brass((65, 69, 72), t, .45, .16); stamp(E_(9) + .02, .4)
t = T(10); brass((65, 70, 74), t, .5, .2); [tack(E_(10) - .5 + i * .09 + .01 * i * i, .24 - .02 * i) for i in range(8)]; stamp(E_(10) + .02, .4)
t = T(11); cork(E_(11) - .35, .3); [M(bell(n), E_(11) - .2 + i * .07, .14, .2, 1.) for i, n in enumerate((77, 81, 84, 89))]; choir((65, 69, 72, 77), E_(11) - .2, .9, .3, .1)
# --- Mr Pym
t = T(12); deep(t, T(17) - t, 38, .17); ticks(t, T(17), .10, .5); M(boom(1.8, 32, 50), t, .3); tack(E_(13) + .05, .3); pn(((62, T(14)), (65, T(14) + .4), (64, T(15)), (57, E_(15)), (62, T(16) + .3), (58, E_(16))), .15); drawer(T(15) + .3, .5, .10)
# --- the back room: a box, exactly my size
t = T(17); waltz(t, T(20), 138, ('Dw', 'Gw', 'Bw', 'Aw'), .55, light=True); [X(bp(noise(.28), 1500, 6000) * np.sin(np.pi * tt(.28) / .28), t + .1 + i * .42, .09, (-.3, .3)[i % 2]) for i in range(4)]; tremm = trem((62, 65, 69), T(18), T(20), .07, .5); creak(T(18) + .3, .7, .10); M(heart(), T(19) + .4, .6)
t = T(20); M(boom(2., 30, 60), t, .35); paper(t, .22, .2); [stamp(T(i) + .05, .3) for i in (20, 21, 22)]; pn(((62, T(20) + .2), (65, T(21)), (69, T(22)), (68, E_(22))), .18); deep(t, T(23) - t, 38, .13)
t = T(23); F('giggle', t + .1, .10, 1.05); waltz(t, E_(24) + .15, 150, ('Fw',), .5, light=True); M(pizz(65), E_(24) - .1, .25)
# --- empty. One yellow mitten
t = T(25); erase(t, .9, .14); deep(t, T(27) - t, 38, .12); creak(t + .05, .5, .08); M(bell(81), T(26) + .1, .15, 0, 1.); M(heart(), E_(26) + .1, .8); M(heart(), E_(26) + .66, .9); trem((62, 65, 68), E_(26), T(27) + .2, .10, .6); M(boom(2., 30, 70), E_(26) + .64, .4)
# --- six days
t = T(27); ticks(t, T(30), .09, .5); pn(((62, T(27)), (61, T(28) + .4), (57, E_(28))), .17); M(boom(2.4, 28, 60), T(29), .45); M(bell(50), T(29), .28, 0, 1.)
t = T(30); white(t, E_(34) - t + .2, .06); P((38, 50, 57, 62), t, E_(34) - t, .12, 700, .6, .6); erase(T(31), 1.1, .12); [(erase(T(i) + .2, .7, .16), M(bell(n), T(i), .16, 0, 1.)) for i, n in ((32, 74), (33, 72), (34, 69))]; M(heart(), T(33) + .6, .6); M(heart(), T(34) + .3, .6)
# --- one of the things
t = T(35); waltz(t, T(38), 108, ('Dw', 'Bw', 'Gw', 'Aw'), .5); lull(t, 60 / 108, piano, .15, 6); M(boom(2., 30, 60), T(37), .3); paper(E_(37) - .3, .25, .2); tack(E_(37), .35)
t = T(38); deep(t, T(39) - t, 34, .2); pn(((58, t), (62, t + .6), (65, E_(38) - .2)), .17); tear(E_(38) + .1, .14, 77)
t = T(39); ticks(t, DUR - 1.45, .14, .5); M(boom(2., 30, 60), t, .35); M(riser(max(.8, DUR - 1.45 - T(40)), 6000), T(40), .22); trem((62, 65, 69), T(40), DUR - 1.45, .11, .6); M(heart(), E_(40), .8)
t = DUR - 1.45; M(boom(2.4, 28, 80), t, .55); M(bell(50), t, .3, 0, 1.); ding(t + .05, .3); P((38, 50, 57, 65), t, 1.3, .16, 700, .02, .5)
if __name__ == '__main__':
    master([(S_(27), E_(27) + .05)], [(T(1) - .12, T(1), .35), (E_(26), E_(26) + .06, .5)], [('hook', 0, T(1)), ('me', T(1), T(2)), ('shelves', T(2), T(6)), ('window', T(6), T(9)), ('king', T(9), T(12)), ('pym', T(12), T(17)), ('box', T(17), T(20)), ('label', T(20), T(23)), ('mitten', T(25), T(27)), ('six', T(27), T(30)), ('blank', T(30), T(35)), ('thing', T(35), T(39)), ('end', T(39), DUR - 1.5)])
