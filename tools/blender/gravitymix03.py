# THE GRAVITY BILL, Part 3: score, sound design and master -> build/gravity3/mix.wav.   python3 tools/blender/gravitymix03.py
import os, sys; os.environ['SER'] = 'gravity'; os.environ['EP'] = '3'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravity_sound import *
_m = lambda i, k: S_(i) + k * (E_(i) - S_(i))
# --- he switched off gravity for my whole town
M(boom(2.4, 28, 100), 0, .55); powerdown(0, 1.4, .24); drive(0, T(5), 150, ('Bg', 'Gg', 'Dg', 'Ag'), 1.); wind(0, _m(5, .62), .18); slide(.1, 1.1, 250, 1200, .13); cheer(.3, 1.4, .14); brass((47, 54, 59), 0, .6, .26); M(taiko(0), T(1), .5); M(taiko(0), E_(1) - .15, .5)
[M(bell(n), T(2) + .1 + i * .13, .14, 0, .8) for i, n in enumerate((79, 76, 79, 76, 79))]; slide(T(2), .7, 300, 900, .09); [M(bell(62), T(3) + .05 + i * .4, .3, 0, 1.) for i in range(2)]; slide(T(3), .7, 350, 950, .09); [moo(T(4) + .1 + i * .34, .24, .8) for i in range(4)]; boing(E_(4) - .1, .1)
t = T(5); M(riser(max(.6, _m(5, .62) - t), 8000), t, .32); slide(t, max(.5, _m(5, .62) - t), 1500, 300, .16); u = _m(5, .62); snowfx(u, .9, 1.2); glasshit = F('glass_breaking_03', u, .2, .9, 0, .3); M(boom(2.4, 28, 110), u, .8); M(crash(1.6), u, .16); impact(u, .4)
# --- you people never said thank you for the ground
t = T(6); lowg(t, T(8) - t, 33, .17); machine_(t, T(12) - t, .07, 50); iron(t + .1, .5); iron(t + .75, .5); iron(T(7) + .05, .5); pn(((57, T(7) + .1), (56, E_(7))), .16)
t = T(8); tiptoe(t, T(12), 120, (62, 0, 64, 66, 64, 0, 57, 0), .13, (38, 38, 35, 33)); slide(T(9) + .1, .6, 400, 1100, .10); M(pizz(57), E_(8), .25); M(taiko(0), E_(10) - .2, .6); iron(E_(10) - .2, .5); M(heart(), E_(10) + .1, .6)
# --- who pays yours?
t = T(12); M(pizz(62), t, .25); M(pizz(66), E_(12), .25); t = T(13); trem((57, 62, 66), t, T(14), .07, .6); M(heart(), E_(13), .7); M(pizz(57), T(14) + .05, .3)
t = T(15); brr = [X(bp(noise(.05), 1800, 7000) * np.exp(-tt(.05) * 60), t + i * .055, .18, .1, .1) for i in range(int((T(16) - t) / .055))]; machine_(t, T(16) - t, .12, 60); t = T(16); M(boom(2., 28, 80), t, .45); brass((45, 50, 56), t, .6, .22); stamp(E_(16) - .1, .8); powerdown(E_(16), .7, .22)
t = T(17); M(pizz(62), t + .1, .3); iron(t + .1, .4); t = T(18); slide(t - .05, .9, 300, 1500, .2); M(crash(.8), t, .07); thump(E_(18) + .1, .5); boing(E_(18) + .12, .14)
# --- I climbed down his shoelaces
t = T(19); drive(t, T(21), 144, ('Dg', 'Ag', 'Bg', 'Gg'), .9, fun=True); [rope_(t + .1 + i * .33, .2, .18) for i in range(5)]; dn_(t, .18, None, .16, 9); M(taiko(0), T(20), .5); t = T(21); M(riser(max(.8, T(22) - t), 8000), t, .3); trem((62, 66, 69, 74), t, T(22), .10, .6); M(heart(), t + .2, .7); M(heart(), t + .8, .8)
t = T(22); M(boom(2., 28, 80), t, .5); X(np.sin(2 * np.pi * 1800 * tt(.3)) * np.exp(-tt(.3) * 14), t, .10, 0, .4); lowg(t, T(26) - t, 33, .15); t = T(24); wind(t, T(26) - t, .14); choir((57, 62, 65, 69), t, T(26) - t, .30, .4); M(boom(2., 28, 60), T(25), .35); M(heart(), E_(24), .7); M(heart(), E_(25), .8); M(heart(), E_(25) + .5, .6)
# --- so I didn't switch it. I turned it
t = T(26); tune(DN[:4], t + .1, .42, piano, .17); t = T(27); powerup(t, 2.2, .16); creak(t + .1, .9, .14, 110, 170); M(bell(81), E_(27), .2, 0, 1.); P((38, 50, 57, 62, 66), t, T(29) - t + .2, .16, 1500, .5, .4); ticks_ = tick(T(28), T(29), .5, .07); creak(T(28) + .2, .8, .10, 100, 150); machine_(T(28), T(30) - T(28), .06, 46, 58); bed('crickets', T(29), T(30), .05); M(heart(), E_(28), .4)
# --- it snowed houses
t = T(30); M(boom(2.4, 30, 80), t, .4); P((38, 50, 57, 62, 66, 69), t, T(31) - t + .2, .2, 2200, .2, .6); choir((62, 66, 69, 74), t, T(31) - t, .45, .3); dn_(t, .30, None, .2, 17); dn_(t, .30, bell, .09, 17, 12); [M(bell(n), t + .2 + i * .25, .07, rng.uniform(-.7, .7), 1.) for i, n in enumerate((93, 90, 88, 86, 93, 90, 86, 88, 93, 90))]; sparkle(t + .4, .12); sparkle(t + 1.6, .10); thump(_m(30, .75), .2); thump(E_(30) + .3, .25)
t = T(31); town(t, T(35), 132, ('Dg', 'Gg', 'Ag', 'Dg'), .95); thump(E_(31) - .2, .5); boing(E_(31) - .1, .12); M(pizz(74), E_(32), .2); splash(T(33) + .3, .4); cheer(T(33) + .6, .8, .08); M(bell(86), E_(34), .18, 0, 1.); M(pizz(62), E_(34) + .1, .25)
t = T(35); pad_ = P((38, 50, 57, 62, 66), t, T(36) - t + .1, .15, 1300, .3, .4); tune(DN[:5], t, .28, piano, .17); M(heart(), E_(35), .5)
t = T(36); town(t, T(38), 138, ('Dg', 'Ag', 'Gg', 'Dg'), 1.1, mel=DN); brass((57, 62, 66, 69), t, .5, .22); [thump(E_(37) - .25 + i * .12, .5) for i in range(5)]; cheer(E_(37) - .1, 1.1, .2); boing(E_(37), .1)
# --- and then, on Monday, an envelope came
t = T(38); lowg(t, E_(38) + .15 - t, 33, .14); ticks2 = tick(t, E_(38), .5, .09); M(pizz(62), t, .2); letter(E_(38) - .45, .5); M(heart(), E_(38), .7); u = E_(38) + .1; M(crash(1.), u, .08); M(boom(2., 28, 80), u, .5); brass((45, 50, 56, 62), u, .6, .26); [M(pizz(n), u + .5 + i * .16, .3) for i, n in enumerate((66, 62, 57, 50))]; M(bell(50), u, .25, 0, 1.)
t = DUR - 1.0; town(t, DUR - .3, 150, ('Dg',), .9); M(bell(86), t, .2, 0, 1.)
if __name__ == '__main__':
    master([(S_(22), E_(23) + .05)], [(_m(5, .62) + .9, T(6), .35), (E_(13) + .1, T(14), .5), (E_(25) + .6, T(26), .5)], [('hook', 0, T(2)), ('up', T(2), T(5)), ('hit', T(5), T(6)), ('thank', T(6), T(8)), ('ceiling', T(8), T(12)), ('who', T(12), T(17)), ('shoes', T(17), T(19)), ('hand', T(19), T(22)), ('look', T(22), T(26)), ('turn', T(26), T(30)), ('snowed', T(30), T(31)), ('home', T(31), T(36)), ('free', T(36), T(38)), ('end', T(38), DUR - .4)])
