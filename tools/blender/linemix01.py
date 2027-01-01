# THE QUEUE, Part 1: score, sound design and master -> build/line1/mix.wav.   python3 tools/blender/linemix01.py
import os, sys; os.environ['SER'] = 'line'; os.environ['EP'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from line_sound import *
_m = lambda i, k: S_(i) + k * (E_(i) - S_(i))
# --- eleven years. Nobody knows what it is for. Today, I'm next
M(boom(1.8, 34, 70), 0, .35); march(0, T(2), 132, lv=1.1); onestep(.1, .34); shuffle(0, T(2), .12); boing(E_(1) - .1, .10)
t = T(2); M(riser(max(.5, E_(2) - t), 7000), t, .22); stamp(E_(2) - .28, .6); ding_ = M(bell(88), E_(2) - .25, .22, 0, 1.); cheer(E_(2) - .2, .9, .12)
# --- over the hills, under the river, twice round the school
t = T(3); march(t, T(5), 144, ('Gq', 'Dq', 'Eq', 'Cq', 'Gq', 'Cq', 'Dq', 'Dq'), 1., 2); whoosh(t, .7, .3); wind(t, _m(3, .34) - t, .12); [drip(_m(3, .34) + i * .16, .18) for i in range(4)]; wash(_m(3, .34), 1.0, .10, 300, 1500); [M(bell(n), _m(3, .62) + .1 + i * .16, .12, 0, .8) for i, n in enumerate((79, 76, 79, 76))]; onestep(T(4) + .1, .4); M(taiko(0), T(4), .4)
# --- one rule
t = T(5); M(boom(1.8, 30, 60), t, .4); low_(t, T(7) - t, 28, .15); [M(heart(), T(i) + .2, .4) for i in (5, 6)]; whoosh(E_(6) - .4, .6, .35, 300, 2200); M(pizz(55), E_(6), .3); pea(T(7) - .02, .5, .22); stamp(T(7) + .1, .3)
# --- a life in a queue
t = T(8); march(t, T(13), 120, ('Gq', 'Eq', 'Cq', 'Dq'), .9, 1, inst=bell, oc=0); [M(bell(n), E_(8) - .5 + i * .1, .12, (-.4, .4)[i % 2], .9) for i, n in enumerate((79, 83, 86, 91))]; cheer(T(8) + .6, .9, .10); F('cute_01', T(9) + .4, .10, 1.5); [onestep(T(10) + .15 + i * .55, .12) for i in range(3)]; boing(E_(11) - .1, .10); [pop(T(12) + .2 + i * .18, .13) for i in range(5)]
# --- soup. A dragon. The toilet
t = T(13); slurp(t + .1, .2); pad_(t, T(15) - t, 'Cq', .14, 1500); choir((64, 67, 72), T(14), T(15) - T(14), .25, .3); t = T(15); F('dragon_roar', t + .1, .22, 1.3, 0, .3, 0, 1.0); brass((55, 58, 62), t, .5, .22); stampf_ = M(taiko(0), t, .5); t = T(16); tiptoe(t, T(17), 120, (67, 0, 66, 67, 69, 0, 62, 0), .14, (31, 31, 38, 38)); X(wash_ := lp(noise(.9), 900) * np.exp(-tt(.9) * 3), E_(16) - .1, .12, 0, .2)
# --- Grandad: sixty years
t = T(17); pad_(t, T(20) - t, 'Eq', .13, 900); tune(RND, t + .1, .46, piano, .18); M(heart(), E_(18), .4); ticks__ = tick(T(18), T(19), .5, .05); stretch(E_(19), 79, .16)
# --- the soup lady goes in. Nobody in front of me
t = T(20); doorknob(t + .2, .5); low_(t, T(22) - t, 28, .13); trem((59, 62, 66), T(21), T(22), .08, .5); M(heart(), T(21) + .1, .7); M(heart(), E_(21), .8); t = T(22); M(bell(83), t, .28, .1, .7); M(taiko(0), t, .5); M(crash(.8), t, .05)
t = T(23); march(t, T(25), 152, lv=.8, voices=2); cheer(t, T(25) - t, .16); t = T(25); [(M(taiko(0), T(i), .45), M(heart(), T(i) + .5, .7)) for i in (25, 26, 27)]; X(bp(noise(.5), 1200, 6000) * np.abs(np.sin(2 * np.pi * 4 * tt(.5))), T(25) + .2, .14); X(bp(noise(.35), 2500, 8000) * np.sin(np.pi * tt(.35) / .35), T(26) + .2, .12); M(riser(max(1., E_(27) - t), 8000), t, .26); trem((59, 62, 66, 71), T(25), E_(27), .09, .6); doorknob(T(27) + .15, .8)
# --- a lady's back. The same lady
t = T(28); M(boom(2., 30, 60), t, .3); wind(t, T(30) - t, .06); M(pizz(62), t + .3, .25); M(pizz(61), t + .7, .25); t = T(29); tuba_ = [M(pizz(n), t + i * .22, .3) for i, n in enumerate((55, 54, 50))]
t = T(30); march(t, T(33), 120, lv=.7, voices=1, drums=False); slurp(T(32) + .1, .12); boing(E_(31), .12)
# --- the hills. The river. The school. Twice
t = T(33); low_(t, T(38) - t, 28, .14); ticks_ = tick(t, T(38), .5, .08); [(M(taiko(0), T(i), .3 + .06 * k), stretch(T(i), (71, 74, 76, 79)[k], .16)) for k, i in enumerate((34, 35, 36, 37))]; rnd(T(33), T(38), .30, piano, .10); M(riser(max(1., T(39) - T(36)), 7000), T(36), .26)
t = T(38); white(t, T(39) - t, .05); M(heart(), t + .3, .8); t = T(39); M(boom(2.6, 26, 100), t, .6); M(crash(1.8), t, .12); brass((43, 50, 55, 59), t, 1.1, .28); whoosh(t, 1.4, .4, 200, 2500); march(t + .3, T(41) - .2, 144, ('Gq', 'Dq', 'Eq', 'Cq'), .8, 2)
# --- there is no front. Now I'm last
t = T(41); pad_(t, DUR - t - .4, 'Eq', .13, 800); tune(RND[:8], t + .1, .34, piano, .17); M(pizz(55), T(42) + .1, .3); onestep(E_(42) + .05, .3); boing(E_(42), .08)
t = DUR - 1.45; M(boom(2.4, 28, 80), t, .55); brass((40, 47, 52, 55), t, 1., .2); rnd(t, DUR - .3, .24, bell, .16); M(bell(52), t, .28, 0, 1.)
if __name__ == '__main__':
    master([(S_(7), E_(7) + .05), (S_(15), E_(15)), (S_(22), E_(24) + .05)], [(E_(21) + .05, T(22), .4), (E_(27) + .15, T(28), .4), (E_(38) + .0, T(39), .4)], [('hook', 0, T(3)), ('over', T(3), T(5)), ('rule', T(5), T(8)), ('life', T(8), T(13)), ('guess', T(13), T(17)), ('grandad', T(17), T(20)), ('next', T(20), T(25)), ('door', T(25), T(28)), ('lady', T(28), T(33)), ('ours', T(33), T(41)), ('last', T(41), DUR - 1.5)])
