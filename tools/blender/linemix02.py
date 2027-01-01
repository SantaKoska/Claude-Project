# THE QUEUE, Part 2: score, sound design and master -> build/line2/mix.wav.   python3 tools/blender/linemix02.py
import os, sys; os.environ['SER'] = 'line'; os.environ['EP'] = '2'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from line_sound import *
_m = lambda i, k: S_(i) + k * (E_(i) - S_(i))
# --- the queue is a circle
M(boom(2.2, 28, 90), 0, .55); M(crash(1.2), 0, .08); whoosh(0, 1.3, .4, 200, 2200); march(0, T(2), 144, lv=1., voices=2); onestep(.1, .35); brass((43, 50, 55, 59), 0, .8, .24); M(pizz(55), T(2) + .1, .3); M(pizz(54), T(2) + .5, .3); low_(T(2), T(3) - T(2), 28, .12)
# --- shh, you'll lose your place
t = T(3); tiptoe(t, T(7), 116, (67, 0, 66, 67, 69, 0, 62, 0), .13, (31, 31, 38, 38)); X(bp(noise(.45), 2500, 9000) * np.sin(np.pi * tt(.45) / .45), t, .10); boing(E_(6) - .15, .12); sparkle(T(6) + .2, .10); slurp(T(4) + .9, .08)
# --- I stepped out
t = T(7); M(riser(max(1., T(8) - t), 7000), t, .28); low_(t, T(8) - t, 28, .16); M(heart(), t + .3, .7); M(heart(), t + .9, .8); t = T(8); M(boom(2.4, 28, 90), t, .6); onestep(t + .05, .3); cheer_ = F('ooh', E_(8) + .1, .16); white(t + .15, E_(8) + .3 - t, .05)
t = T(9); meadow(t, T(10), .14); crunch(t + .15, .22); M(bell(79), E_(9) - .1, .2, 0, 1.); pad_(t, T(10) - t, 'Gq', .14, 1500)
# --- back in line!
t = T(10); pea(t - .02, .5, .24); drive(t, T(12), 160, ('Gq', 'Eq'), .9, fun=True); pea(T(11) - .02, .6, .2); [step(t + i * .17, .24, (-.3, .3)[i % 2]) for i in range(int((T(12) - t) / .17))]; whoosh(T(11), .4, .3)
t = T(12); M(crash(.7), t, .05); low_(t, T(15) - t, 28, .12); M(taiko(0), T(13), .5); M(taiko(0), T(14), .5); M(pizz(52), E_(14) + .05, .3); M(pizz(50), E_(14) + .35, .3); M(heart(), T(14) + .4, .6)
# --- forty years of whistling
t = T(15); pad_(t, T(17) - t, 'Eq', .13, 800); tune(RND[:10], t + .1, .44, piano, .18); pea(t + .2, .9, .025); ticks_ = tick(t, T(16), .5, .05); crunch(T(16) + .4, .18); click(E_(16) - .15, .6); stretch(E_(16), 76, .16)
# --- every one of them was looking at the back of somebody's head
t = T(17); march(t, T(19), 104, ('Eq', 'Cq', 'Aq', 'Bq'), .6, 1, drums=False); [M(taiko(0), x, .25) for x in (T(18), _m(18, .30), _m(18, .66))]; shuffle(T(18), T(19) - T(18), .09); t = T(19); M(pizz(59), t + .1, .25); M(heart(), E_(19) - .1, .7)
t = T(20); whoosh(t, .5, .35); M(boom(1.8, 30, 60), t, .35); pad_(t, T(22) - t, 'Cq', .18, 2000, .1); choir((60, 64, 67, 72), t, T(21) - t, .3, .2); sparkle(t + .1, .12); M(riser(max(.8, T(22) - T(21)), 6000), T(21), .2); trem((60, 64, 67), T(21), T(22), .08, .5)
# --- I walked all day
t = T(22); march(t, T(25), 112, ('Gq', 'Cq', 'Gq', 'Dq'), .85, 2, drums=False, inst=bell); meadow(t, T(28), .13); [crunch(t + i * .5, .13) for i in range(int((T(25) - t) / .5))]; [stretch(T(i), n, .14) for i, n in ((23, 79), (24, 83), (25, 86))]
t = T(25); pad_(t, T(28) - t, 'Cq', .17, 1900, .5); choir((60, 64, 67, 71), T(26), T(27) - T(26) + .2, .32, .5); sparkle(t + .2, .14); M(boom(2., 28, 60), T(26), .3); tune(RND[:8], T(26), .32, bell, .14, 12)
# --- a very old man, tying his shoe
t = T(27); tune(RND, t + .1, .46, piano, .18); ticks_ = tick(T(28), E_(28), .5, .07); lace(T(28) + .2, .24); M(pizz(55), E_(28), .2); M(heart(), E_(28) + .3, .5)
t = T(29); wind(t, DUR - t, .07); M(bell(74), t + .1, .15, 0, 1.); M(bell(79), T(30) + .1, .15, 0, 1.); t = T(31); low_(t, DUR - 1.45 - t, 28, .18); M(heart(), t + .2, .7); M(heart(), t + .9, .8); trem((59, 62, 65), t, DUR - 1.45, .09, .6); M(riser(max(.8, DUR - 1.45 - t - .2), 6000), t + .1, .24)
t = DUR - 1.45; M(boom(2.4, 28, 80), t, .55); brass((40, 47, 52, 55), t, 1., .2); rnd(t, DUR - .3, .24, bell, .16); M(bell(52), t, .28, 0, 1.)
if __name__ == '__main__':
    master([(S_(6), E_(6)), (S_(10), E_(13) + .05)], [(E_(8) + .32, T(9) + .02, .4), (E_(19) + .02, T(20), .35)], [('hook', 0, T(3)), ('shh', T(3), T(7)), ('out', T(7), T(10)), ('chase', T(10), T(12)), ('who', T(12), T(15)), ('forty', T(15), T(17)), ('heads', T(17), T(20)), ('side', T(20), T(22)), ('walk', T(22), T(25)), ('tree', T(25), T(27)), ('man', T(27), DUR - 1.5)])
