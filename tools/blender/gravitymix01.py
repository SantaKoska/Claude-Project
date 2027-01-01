# THE GRAVITY BILL, Part 1: score, sound design and master -> build/gravity1/mix.wav.   python3 tools/blender/gravitymix01.py
import os, sys; os.environ['SER'] = 'gravity'; os.environ['EP'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravity_sound import *
_m = lambda i, k: S_(i) + k * (E_(i) - S_(i))
# --- in my town you pay for gravity. This month we couldn't
M(boom(2.2, 30, 90), 0, .5); slide(.02, .9, 300, 1100, .14); wind(0, T(2), .12); floaty_(0, T(1), ('Dg',), .2); up_(.1, .15, None, .2, 9); rope_(.5, .6, .18); t = T(1); M(crash(.7), t, .05); M(pizz(62), t, .3); rope_(t + .2, .5, .2); slide(E_(1) - .1, .5, 500, 1500, .12)
# --- one envelope, every Monday
t = T(2); town(t, T(5), 138, mel=DN[:12], oc=-12, lv=1.); [pop(W(2, k) if k < 3 else t, .2) for k in range(3)]; letter(T(3) + .2, .4); thump(T(4) + .1, .4); thump(E_(4) - .2, .3); t = T(5); M(pizz(57), t, .3); M(pizz(56), t + .3, .3); M(heart(), E_(5), .6)
# --- bye, Mr Lopez
t = T(6); town(t, T(8), 126, ('Dg', 'Gg'), .7, drums=False); slide(T(7), .9, 380, 900, .12); M(bell(83), T(7) + .1, .14, 0, .9); t = T(8); floaty_(t, T(10), ('Gg', 'Dg'), .15); up_(t, .22, None, .15, 9); wind(t, T(10) - t, .10)
t = T(10); floaty_(t, T(12), ('Bg', 'Gg'), .11); wash(t, 1.6, .10, 250, 1400); M(piano(66), T(11), .18); M(piano(62), T(11) + .6, .17); M(heart(), E_(11), .5)
# --- we sold the car, the piano; we paid the gravity. The red envelope
t = T(12); lowg(t, T(13) - t, 33, .14); powerdown(t, 1.1, .18); town(T(13), T(16), 126, ('Bg', 'Gg', 'Eg', 'Ag'), .75); motor = X(lp(saw(70, tt(.9)), 500) * np.exp(-tt(.9) * 1.5), T(13) + .2, .16, .3, .2); [M(piano(n), T(14) + i * .07, .12, 0, .5) for i, n in enumerate((62, 66, 69, 74, 78, 74, 69, 62))]; stamp(E_(15) - .1, .5)
t = T(16); M(riser(max(.6, E_(16) - t - .2), 6000), t, .2); letter(E_(16) - .5, .5); M(boom(2., 28, 70), E_(16) - .2, .4); brass((45, 52, 57), E_(16) - .2, .7, .22)
t = T(17); lowg(t, T(19) - t, 33, .17); ticks_ = tick(t, T(19), .5, .10); [thump(t + i * .4, .3) for i in range(2)]; M(bell(50), E_(17), .25, 0, 1.); M(pizz(57), E_(18), .25)
# --- stones, ropes, nails
t = T(19); drive(t, T(23), 150, ('Bg', 'Gg', 'Dg', 'Ag'), .9, fun=True); [thump(T(20) + .15 + i * .2, .35) for i in range(4)]; rope_(T(21) + .1, .6, .24); nail(T(22) + .2, 4, .28, .4); M(riser(max(.7, T(23) - T(22)), 6000), T(22), .2)
# --- midnight. First the soup, then the cat, then us
t = T(23); [M(bell(50), t + i * .55, .34, 0, 1.) for i in range(2)]; lowg(t, T(24) - t, 33, .14); M(heart(), t + .9, .8); t = T(24); floaty_(t, T(27), ('Dg', 'Gg', 'Ag'), .13); soupfx(t + .2, .2); slide(t, .6, 500, 900, .10); slide(T(25), .5, 600, 1300, .11); meow(T(25) + .3, .17); slide(T(26), .9, 300, 1000, .14); up_(t, .24, None, .17, 12)
t = T(27); rope_(t + .3, .8, .26); town(t, T(28), 126, ('Dg', 'Ag'), .6, drums=False); rope_(E_(27) - .3, .4, .3); M(taiko(0), E_(27) - .2, .6); t = T(28); M(crash(1.), t, .08); cheer(t, .9, .16); brass((57, 62, 66, 69), t, .5, .24)
# --- so the house came too
t = T(29); F('rock_breaking_01', t + .05, .4, .8, 0, .3); F('cave_in', t, .22, 1., 0, .3, 0, 2.); M(boom(2.6, 28, 100), t, .7); creak(t + .1, .9, .2, 90, 160); M(riser(max(.6, _m(29, .45) - t), 7000), t, .25); u = _m(29, .45); glasshit_ = F('rock_falling_01', u, .3, .9, 0, .3, 0, 2.); slide(u, 1.2, 180, 900, .18)
t = T(30); town(t - .1, T(33), 144, ('Dg', 'Ag', 'Gg', 'Ag'), 1.05, mel=UP, oc=0); wind(t, T(33) - t, .15); [M(bell(n), T(30) + .2 + i * .14, .12, 0, .8) for i, n in enumerate((79, 76, 79, 76))]; [X(np.sin(2 * np.pi * np.cumsum(2400 + 700 * np.sin(2 * np.pi * 9 * tt(.22))) / SR) * np.sin(np.pi * tt(.22) / .22), T(31) + .1 + i * .25, .06, (-.5, .5)[i % 2], .4) for i in range(4)]; whoosh(T(32), 1., .4, 200, 3000); white(T(32) + .2, E_(32) - T(32), .08)
# --- and then I saw lights. A whole city
t = T(33); trem((62, 66, 69), t, E_(33), .06, .4); pad = P((38, 50, 57, 62, 66), t, T(34) - t, .16, 1500, .6, .4); [M(bell(n), t + .5 + i * .18, .12, (-.5, .5)[i % 2], 1.) for i, n in enumerate((78, 81, 86, 90, 93))]; t = T(34); M(crash(1.2), t, .08); brass((57, 62, 66, 69), t, .6, .26); meow(E_(34) + .02, .12); cheer(t, 1., .12)
t = T(35); floaty_(t, T(37), ('Gg', 'Dg'), .15); cheer(t + .2, 1.5, .09); t = T(36); M(boom(2.4, 30, 80), t, .4); choir((62, 66, 69, 74), t, T(37) - t, .4, .3); sparkle(t + .1, .14)
# --- on the first balcony
t = T(37); up_(t, .30, piano, .15, 8); pad2 = P((43, 55, 59, 62), t, T(39) - t, .13, 1000, .5, .5); M(heart(), E_(37) + .1, .6); M(bell(81), E_(38), .15, 0, 1.); t = T(39); pn(((66, t), (62, E_(39) - .1)), .18); M(heart(), E_(39), .7); t = T(40); lowg(t, DUR - 1.45 - t, 33, .15); M(pizz(57), E_(40) - .1, .3); M(riser(max(.5, DUR - 1.5 - t), 5000), t, .16)
t = DUR - 1.45; M(boom(2.4, 28, 80), t, .55); brass((38, 45, 50, 54), t, 1., .2); slide(t, .8, 400, 1400, .10); M(bell(50), t, .28, 0, 1.); [M(harpn(n), t + .05 + i * .07, .14, 0, 1.) for i, n in enumerate((62, 66, 69, 74, 78, 81))]
if __name__ == '__main__':
    master([(S_(28), E_(28) + .05), (S_(34), E_(34) + .05)], [(E_(5) + .02, T(6), .4), (E_(22) + .05, T(23) + .02, .4), (E_(28) + .2, T(29) + .03, .35)], [('hook', 0, T(2)), ('bill', T(2), T(6)), ('lopez', T(6), T(10)), ('gran', T(10), T(12)), ('sold', T(12), T(16)), ('red', T(16), T(19)), ('ready', T(19), T(23)), ('night', T(23), T(27)), ('tied', T(27), T(29)), ('house', T(29), T(33)), ('city', T(33), T(37)), ('balcony', T(37), DUR - 1.5)])
