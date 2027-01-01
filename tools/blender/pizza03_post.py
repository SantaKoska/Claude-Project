# IF I'M LATE, I'M THE PIZZA, Part 3 (SER=pizza EP=3 python3 tools/blender/shpost.py).
from pizza_post import WHO, KEY, clock
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05; e = E_(34) + .15
    return dict(SHOUT=(2, 8, 10, 19, 23), SKIP=set(), ENDAT=DUR - 1.25, ENDCARD='THE END?', TITLE="IF I'M LATE, I'M THE PIZZA", BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY,
        CARDS=[('BUUURP!', E_(20) + .50, w(21), 420, 190, C['amber'])],
        PIX=clock([(e, DUR, 4, 4 - (DUR - e))]),
        IMP=[(0, .0, .04), (w(1), .15, .04), (w(1) + .6 * (E_(1) - S_(1)), .0, .07), (w(2), .20, .05), (w(6), .15, .03), (w(8), .20, .05), (w(10), .18, .05), (w(11), .15, .04), (w(16), .0, .03), (E_(16) + .22, .30, .09), (w(17), .0, .03), (w(19), .18, .04), (E_(20) + .48, .45, .09), (w(21), .25, .04), (w(22) + .45, .15, .05), (w(23), .20, .05), (w(25), .12, .04), (w(26), .15, .04), (w(30), .25, .05), (w(31), .18, .06), (w(32), .12, .03), (e, .12, .03)])
