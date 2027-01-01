# IF I'M LATE, I'M THE PIZZA, Part 1: cards, clock, word colours and impacts (SER=pizza EP=1 python3 tools/blender/shpost.py).
from pizza_post import WHO, KEY, clock
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05; m = S_(35) + .62 * (E_(35) - S_(35))
    return dict(SHOUT=(5, 12, 20, 23, 24), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 1', TITLE="IF I'M LATE, I'M THE PIZZA", BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY,
        CARDS=[('ONE HOUR EARLIER', E_(1) + .32, w(2), 560, 122, WHITE)],
        PIX=clock([(w(3), w(4), 1800, 1793), (w(9), w(10), 700, 690), (w(10), w(12), 1320, 1240), (w(14), w(16), 1002, 940), (w(17), w(18), 541, 520), (w(20), w(21), 66, 48), (m, DUR - 1.5, 47, 42)]),
        IMP=[(0, .0, .03), (1.12, .30, .06), (w(1), .12, .03), (E_(1) + .30, .55, .03), (w(3), .15, .03), (w(4) + .5, .12, .04), (w(5), .22, .05), (w(7), .0, .02), (w(9), .15, .06), (w(10), .18, .04), (w(12), .20, .06), (w(14), .18, .04), (w(16), .12, .03), (w(17), .18, .04), (S_(20) - .42, .18, .04), (w(20), .22, .05), (w(20) + .64, .20, .07), (w(21) + .62, .15, .04), (w(23), .20, .05), (w(24), .12, .04), (w(27), .10, .03), (w(31), .15, .05), (w(33), .10, .03), (w(34), .10, .03)])
