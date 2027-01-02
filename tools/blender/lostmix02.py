# LOST AND FOUND, Part 2: score, sound design and master -> build/lost2/mix.wav.   python3 tools/blender/lostmix02.py
import os, sys; os.environ['SER'] = 'lost'; os.environ['EP'] = '2'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lost_sound import *
# --- somebody lost me. Until midnight
M(boom(2., 30, 80), 0, .5); ticks(0, T(2), .13, .5); drive(.0, T(2), 138, ('Dw', 'Bw'), .75, drums=False); brass((50, 57, 62), 0, .8, .2); M(bell(50), T(1) + .1, .26, 0, 1.); feet(T(1), T(2), 5., .06); scribble(T(1) + 1., .6, .08)
# --- the rule
t = T(2); deep(t, T(4) - t, 38, .17); tack(t + .1, .3); tack(T(3) + .05, .3); pn(((57, t + .2), (62, T(3)), (65, E_(3) - .2)), .16)
t = T(4); waltz(t, T(6), 144, ('Dw', 'Gw', 'Bw', 'C7'), .6); paper(t + .1, .2, .14); [M(bell(n), T(5) + .2 + i * .24, .14, (-.3, .3)[i % 2], 1.) for i, n in enumerate((69, 72, 77, 81))]
# --- down, past keys, kites and somebody's whole Tuesday
t = T(6); drive(t, T(10), 150, ('Fw', 'Dw', 'Bw', 'C7'), .7, drums=False, fun=True); whoosh(t, .9, .3, 300, 1800); creak(t + .1, .9, .09, 260, 140); lull(t + .2, .2, bell, .10, 9)
[M(bell(n), T(7) + .05 + i * .06, .10, (-.5, .5)[i % 2], .8) for i, n in enumerate((93, 96, 91, 98, 95, 100))]; whoosh(T(8), .6, .28); wash(T(8), E_(8) - T(8) + .1, .14, 600, 3000); [pop(T(9) + .1 + i * .13, .10) for i in range(6)]; M(bell(77), E_(9) - .2, .2, 0, 1.)
# --- psst: the Bear
t = T(10); M(crash(.8), t, .05); tiptoe(t + .25, T(13), 112, (65, 0, 69, 70, 69, 0, 62, 0), .13, (38, 38, 34, 36)); creak(T(11) + .1, .35, .07)
t = T(13); waltz(t, T(16), 100, ('Fw', 'Bw', 'Gw', 'C7'), .55); lull(t, .6, piano, .15, 5)
t = T(16); M(boom(2.2, 28, 60), t, .35); deep(t, T(17) - t + .2, 38, .14); tear(E_(16) + .05, .15, 74); M(heart(), E_(16) - .1, .5)
t = T(17); waltz(t, T(20), 104, ('Bw', 'Cw', 'Fw', 'Dw'), .6); lull(t + .1, .5, bell, .11, 6); [pop(E_(19) - .7 + i * .2, .14) for i in range(3)]; tack(E_(19), .2)
# --- shelf four, row Y
t = T(20); tiptoe(t, T(23), 126, (62, 0, 65, 67, 69, 0, 67, 0), .13, (38, 38, 34, 33)); drawer(T(21), .4, .12); ding(T(21) + .05, .12); M(bell(84), T(22) + .2, .16, 0, 1.)
t = T(23); P((53, 60, 65, 69, 76), t, T(24) - t, .17, 2200, .3, .5); choir((65, 69, 72), t, T(24) - t, .3, .3); sparkle(t + .2, .14); sparkle(t + .9, .10)
t = T(24); paper(t, .2, .18); stamp(t + .05, .35); pn(((65, t + .2), (69, T(25)), (62, E_(25))), .18); M(taiko(0), T(26), .5); M(taiko(0), T(27), .6); train_(T(26), T(28) - T(26), .10); M(riser(max(.6, T(28) - T(26)), 4000), T(26), .14); M(heart(), E_(27), .7)
# --- that's private. I opened it
t = T(28); ticks(t, T(30), .07, .5); pn(((60, t), (58, T(29))), .15); t = T(30); cork(t + .18, .55); M(crash(1.4), t + .2, .08); P((41, 53, 60, 65, 69, 72), t + .2, T(32) - t, .18, 2400, .05, .6); choir((65, 69, 72, 77), t + .25, T(32) - t - .3, .30, .2); sparkle(t + .3, .16)
waltz(T(31) + .05, T(32), 131, ('Fw', 'Bw', 'C7', 'Fw'), .45, light=True); [M(bell(n), T(31) + .05 + d, .12, 0, 1.) for n, d in ((72, 0), (69, .42), (70, 1.37), (67, 1.79))]
# --- what happened on the platform
t = T(32); pn(((65, t), (69, t + .5), (67, E_(32) - .1)), .18); wind(t, T(38) - t, .07); deep(t, T(33) - t, 38, .12)
t = T(33); train_(t - .1, T(35) - t + .2, .08); whistle_(t - .25, .7, .15); drive(t, T(34) + .2, 156, ('Dw',), .6); whoosh(E_(33) - .1, .35, .35); [step(t - .1 + i * .09, .14) for i in range(3)]
t = T(34); impact(t + .2, .55); hush_ = t + .32; white(t + .35, T(35) - t, .10); M(bell(38), t + .25, .25, 0, 1.)
t = T(35); train_(t, T(38) - t, .15, rate=5.); pop(t + .5, .2); pop(t + .8, .2); deep(t, T(38) - t, 34, .16); M(bell(81), T(36) + .05, .2, 0, 1.); M(bell(77), T(37) + .05, .2, 0, 1.); drawer(E_(37) - .5, .5, .2); whistle_(E_(37) - .2, .9, .10)
# --- he isn't looking
t = T(38); waltz(t, T(40), 84, ('Dw', 'Bw', 'Gw', 'Aw'), .45); pn(((69, t), (67, t + .7), (65, T(39)), (62, E_(39))), .18); M(boom(2., 28, 50), T(39), .25)
t = T(40); deep(t, DUR - t, 38, .18); lull(t + .1, .48, piano, .17, 6); M(heart(), E_(40) + .1, .8); M(riser(max(.6, DUR - 1.5 - E_(40)), 5000), E_(40), .16); tear(E_(40) + .2, .18, 74)
t = DUR - 1.45; M(boom(2.4, 28, 80), t, .55); M(bell(50), t, .3, 0, 1.); ding(t + .05, .3); P((38, 50, 57, 65), t, 1.3, .16, 700, .02, .5)
if __name__ == '__main__':
    master([(S_(33), E_(33))], [(T(32) - .14, T(32), .4), (T(34) + .33, T(35) - .05, .55)], [('hook', 0, T(2)), ('rule', T(2), T(6)), ('down', T(6), T(10)), ('bear', T(10), T(16)), ('coat', T(16), T(20)), ('shelf', T(20), T(24)), ('memory', T(24), T(28)), ('open', T(28), T(32)), ('train', T(32), T(35)), ('two', T(35), T(38)), ('end', T(38), DUR - 1.5)])
