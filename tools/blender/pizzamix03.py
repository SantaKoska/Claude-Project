# IF I'M LATE, I'M THE PIZZA, Part 3: score, sound design and master -> build/pizza3/mix.wav.   python3 tools/blender/pizzamix03.py
import os, sys; os.environ['SER'] = 'pizza'; os.environ['EP'] = '3'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pizza_sound import *
_m = lambda i, k: S_(i) + k * (E_(i) - S_(i))
# --- forty of us live inside a monster
M(boom(2.2, 30, 90), 0, .5); taran(0, T(1), 138, ('am', 'E7'), .9); honk(.1, .14); t = T(1); lava(t, T(3) - t, .2); brass((33, 45, 51), t, .7, .28); stampf(t, .6); M(riser(1.2, 7000), t, .25); splat(_m(1, .62), .9); M(crash(1.6), _m(1, .62), .14); [splat(_m(1, .62) + .1 + i * .09, .25) for i in range(7)]; drive(t, T(3), 150, ('am', 'E7'), .9); cheer(T(2), 1.2, .2); honk(T(2) + .1, .24, .4)
# --- two ways out. Page two
t = T(3); tiptoe(t, T(5), 120, (69, 0, 68, 69, 71, 0, 64, 0), .14, (33, 33, 28, 28)); boing(E_(4) - .05, .2, 150); belly(t, T(5) - t, .12)
t = T(5); P((45, 57, 61, 64, 69), t, T(7) - t, .15, 1800, .3, .4); X(bp(noise(.3), 1500, 8000) * np.sin(np.pi * tt(.3) / .3), t + .2, .18); M(bell(88), E_(5) - .1, .2, 0, 1.); tarm(T(6), .15, .15, 0, T(7)); M(taiko(0), E_(6) - .2, .4)
# --- the worst food in the world
t = T(7); taran(t, T(12), 156, ('am', 'E7', 'dm', 'am'), 1.1); [(M(taiko(0), T(i), .4), splat(T(i) + .12, .35)) for i in (8, 9, 10, 11)]; [drip(T(10) + .2 + i * .07, .14) for i in range(7)]; grow(T(9) + .1, .6, .14, 1.5); trem((57, 60, 63), T(11), T(12), .12, .7)
t = T(12); M(crash(.7), t, .05); low(t, T(16) - t, 33, .08); pn(((69, t + .1), (68, E_(12)), (64, T(13) + .2)), .17); M(heart(), E_(13), .5); M(tk := taiko(0), T(14), .2); [crunch(T(15) + .25 + i * .1, .24) for i in range(4)]; splat(T(15) + .5, .3); boing(E_(15), .1)
# --- jump!
t = T(16); [(M(taiko(0), W(16, k) - .03, .4 + .1 * k), stampf(W(16, k) - .03, .2)) for k in range(4)]; M(riser(max(.8, E_(16) - t), 8000), t, .35); drive(t, T(17), 150, ('E7',), .7)
t = T(17); belly(t, T(19) - t, .35); grow(t, 1., .3, .5); low(t, T(19) - t, 32, .2); [X(np.sin(2 * np.pi * (90 + 30 * i) * tt(.3)) * np.sin(np.pi * tt(.3) / .3), t + .2 + i * .3, .2, 0, .4) for i in range(5)]
t = T(19); M(crash(1.2), t, .12); cheer(t, .9, .35); brass((57, 61, 64, 69), t, .6, .28); t = T(20); grow(t, 1.1, .5, .5); stampf(t, .8); erase(E_(20), .45, .10)
# --- the burp, and the flight home
t = E_(20) + .48; burp_(t, 1.35, 1.0); M(boom(2.8, 28, 110), t, .8); M(crash(2.2), t + .1, .16); whoosh(t + .2, 1.1, .6, 200, 3500)
t = T(21); taran(t, T(23), 138, ('Am_', 'dm', 'E7', 'Am_'), 1.1, oc=0); cheer(t, 2.0, .28); wind(t, E_(21) - t, .14); choir((61, 64, 69, 73), t, E_(21) - t + .4, .3, .2); sparkle(_m(21, .72), .16); door_bell(T(22) + .3, .25); M(bell(93), E_(22), .18)
# --- three years late
t = T(23); stampf(t, .5); F('hit_05', t, .3, 1.4); tuba(45, T(24), .25, .35); tuba(44, T(24) + .3, .25, .35); tuba(40, T(25), .4, .35); brass((45, 51), T(25), .5, .2); low(t, T(26) - t, 33, .16)
t = T(26); M(boom(1.8, 28, 60), t, .4); tick(t, T(29), .5, .09); grow(T(27), .7, .15, .55); low(t, T(29) - t, 33, .12); X(bp(noise(.3), 1500, 8000) * np.sin(np.pi * tt(.3) / .3), E_(28) - .2, .18)
t = T(29); pn(((69, t + .1), (71, t + .6), (72, E_(29) - .1)), .18); M(riser(max(.6, T(30) - t), 5000), t, .2); M(boom(2., 28, 70), T(30), .55); [stampf(T(30) + .1 + i * .28, .5) for i in range(2)]; gulp_(E_(30) + .04, .9)
# --- now he does the deliveries
t = T(31); taran(t, T(34), 140, ('Am_', 'E7', 'Am_', 'dm', 'Am_', 'E7', 'Am_', 'Am_'), 1.05); moped(t, 1.5, .14); honk(t + .6, .2); grow(E_(31), .6, .12, 1.3); cheer(T(32) + .3, 1.2, .12); [pop(T(32) + .2 + i * .12, .14) for i in range(5)]; sparkle(E_(32), .14)
t = T(34); M(pizz(57), t, .3); grow(t, .8, .16, .55); t = E_(34) + .1; taran(t, DUR - .5, 132, ('Am_', 'E7', 'Am_'), 1., mel=False); tarm(t, 60 / 132 / 3, .2, 0, DUR - .5, 0, 8); tarm(t, 60 / 132 / 3, .1, 12, DUR - .5, 0, 8); P((45, 57, 61, 64, 69), t, DUR - t - .5, .18, 2200, .1, .5)
t = DUR - 1.3; M(boom(2., 30, 70), t, .4); brass((57, 61, 64, 69), t, .6, .24); door_bell(t + .25, .32); M(crash(1.2), t, .07)
if __name__ == '__main__':
    master([(S_(2), E_(2) + .05), (S_(16), E_(16) + .05), (S_(19), E_(20) + .05), (S_(23), E_(25) + .05)], [(E_(20) + .1, E_(20) + .46, .25)], [('hook', 0, T(3)), ('ways', T(3), T(5)), ('page', T(5), T(7)), ('worst', T(7), T(12)), ('onion', T(12), T(16)), ('jump', T(16), T(19)), ('burp', T(19), T(21)), ('home', T(21), T(23)), ('late', T(23), T(26)), ('his', T(26), T(31)), ('now', T(31), T(34)), ('end', T(34), DUR - .6)])
