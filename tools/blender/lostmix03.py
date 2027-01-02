# LOST AND FOUND, Part 3: score, sound design and master -> build/lost3/mix.wav.   python3 tools/blender/lostmix03.py
import os, sys; os.environ['SER'] = 'lost'; os.environ['EP'] = '3'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lost_sound import *
# --- and now he stands at the window
M(boom(2., 30, 80), 0, .45); drive(0, T(2), 132, ('Dw', 'Bw', 'Gw', 'Aw'), .7, drums=False); pn(((69, .1), (67, .6), (65, T(1)), (62, E_(1))), .18); M(bell(81), .05, .2, 0, 1.); cork(T(1) + .2, .2)
t = T(2); ding(t + .15, .3); P((41, 53, 60, 65), t, T(3) - t, .18, 1400, .2, .4); trem((65, 69, 72), t, T(3), .08, .6); M(heart(), t + .4, .7); glasshit(E_(2) - .1, .3)
t = T(3); waltz(t, T(6), 92, ('Fw', 'Dw', 'Bw', 'C7'), .5); lull(t + .1, .62, piano, .15, 5); tear(E_(5), .14, 74)
t = T(6); ticks(t, T(9), .08, .5); scribble(t, .5, .1); deep(t, T(9) - t, 38, .14); M(boom(1.8, 28, 50), T(8), .3); ding(T(9) + .05, .5); M(taiko(0), T(9), .5)
# --- I screamed. Nothing came out
t = T(10); M(riser(max(.5, E_(10) - t), 7000), t, .10); [glasshit(E_(10) - .05 + i * .16, .15) for i in range(3)]; M(crash(1.0), E_(10), .05); white(E_(10), T(13) - E_(10), .05); erase(E_(10), .5, .09); deep(T(11), T(13) - T(11), 38, .14); M(heart(), T(12), .7); stamp(E_(12) - .05, .3)
# --- singing isn't speaking
t = T(13); tiptoe(t, T(15), 112, (65, 0, 69, 70, 69, 0, 62, 0), .13, (38, 38, 34, 36)); creak(t + .05, .3, .06); M(bell(89), E_(14), .2, 0, 1.)
t = T(15); cork(t + .25, .4); [M(bell(n), T(16) + .05 + d, .15, 0, 1.) for n, d in ((72, 0), (69, .42), (70, 1.37), (67, 1.79))]; P((41, 53, 60, 65, 69), t, T(17) - t, .15, 1800, .4, .6); choir((65, 69, 72), E_(15), T(17) - E_(15), .22, .5); sparkle(E_(15) + .1, .12); sparkle(T(16), .12)
waltz(T(16), T(17), 100, ('Fw', 'Bw', 'Gw', 'C7'), .6); step(E_(15) + 1.05, .3)
t = T(17); deep(t, T(19) - t, 34, .10); ticks(t, T(19), .07, .5); scribble(T(18) + .5, .6, .09)
# --- about this high. The best thing I ever had
t = T(19); waltz(t, T(22), 96, ('Bw', 'Cw', 'Dw', 'Fw'), .7, 9); lull(t, 60 / 96, piano, .17, 9); P((46, 58, 65, 70), t, T(21) - t, .12, 1200, .5, .5); P((48, 60, 64, 67, 72), T(21), T(22) - T(21), .18, 2000, .4, .3); M(riser(max(.7, T(22) - T(21)), 6000), T(21), .22); choir((65, 69, 72, 77), T(21), T(22) - T(21), .3, .6); [M(heart(), T(21) + i * .8, .5) for i in range(3)]
# --- FOUND
t = T(22); stamp(t + .16, .36); M(boom(2.0, 30, 70), t + .16, .22); M(crash(1.6), E_(22), .10); brass((65, 69, 72, 77), E_(22) - .05, .6, .26); ding(E_(22), .34); choir((65, 69, 72, 77, 81), E_(22) - .1, 1.6, .24, .2)
t = T(23); drive(t, T(25), 132, ('Fw', 'Bw', 'Cw', 'Fw'), .55); whoosh(t, .5, .35); tune(LULL, t, 60 / 132, bell, .10); cheer(E_(24) - .3, 1.0, .08); [M(taiko(0), t + i * .4545, .18) for i in range(6)]; P((53, 57, 60, 65, 69), t, T(25) - t, .2, 2400, .1, .5)
# --- then the Bear looked back
t = T(25); tiptoe(t, T(26), 120, (65, 69, 72, 69, 70, 67, 65, 0), .13, (41, 41, 34, 36)); M(boom(1.8, 28, 60), T(26), .35); pn(((65, T(26) + .1), (62, E_(26) - .1)), .18); deep(T(26), T(29) - T(26), 38, .13); [pop(T(27) + .2 + i * .25, .1) for i in range(3)]; paper(T(28) + .6, .25, .2); M(heart(), E_(28) - .3, .7)
t = T(29); M(boom(2.4, 28, 70), t, .45); M(bell(50), t, .3, 0, 1.); pn(((62, t + .2), (65, E_(29)), (64, T(30) + .1), (57, E_(30))), .18); deep(t, T(31) - t, 34, .18); ticks(T(30), T(31), .12, .5)
# --- I'd like to hand something in
t = T(31); waltz(t, T(34), 88, ('Bw', 'Cw', 'Dw', 'Bw'), .6); lull(t, 60 / 88, piano, .16, 7); tack(E_(32) + .1, .35); tear(E_(33) + .1, .16, 77)
t = T(34); P((46, 53, 58, 62, 65), t, T(35) - t + .1, .2, 1500, .3, .4); pn(((70, t + .1), (69, t + .7), (65, E_(34))), .2); M(heart(), E_(34) + .1, .6); choir((58, 62, 65, 70), T(35), E_(35) - T(35) + .4, .3, .4)
# --- the song, whole. CLOSED. The door stays open
t = E_(35) + .12; waltz(t, DUR - .6, 104, ('Fw', 'Dw', 'Bw', 'C7', 'Fw'), .95); tune(LULL, t, 60 / 104, bell, .2); tune(LULL, t, 60 / 104, piano, .13, -12); P((41, 53, 60, 65, 69), t, DUR - t - .7, .17, 2000, .2, .8); choir((65, 69, 72, 77), t, 2.6, .35, .3); stamp(t + 1.3, .35); creak(t + 2.9, .6, .07); bed('crickets', t + 1.2, DUR, .04)
t = DUR - 1.3; M(bell(77), t, .25, 0, 1.); M(bell(65), t, .25, 0, 1.); M(boom(2., 30, 60), t, .3); ding(t + .35, .25)
if __name__ == '__main__':
    master([(S_(9), E_(9) + .05), (S_(22), E_(22) + .05)], [(E_(10) + .05, T(11), .4), (E_(21) + .02, T(22) + .02, .3)], [('hook', 0, T(3)), ('hello', T(3), T(6)), ('next', T(6), T(10)), ('scream', T(10), T(13)), ('song', T(13), T(17)), ('best', T(19), T(22)), ('found', T(22), T(25)), ('back', T(25), T(29)), ('boy', T(29), T(31)), ('handin', T(31), T(34)), ('right', T(34), E_(35)), ('end', E_(35) + .1, DUR - .7)])
