# THE GRAVITY BILL, Part 3: cards, word colours and impacts (SER=gravity EP=3 python3 tools/blender/shpost.py).
from gravity_post import WHO, KEY, meter
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(22, 23), SKIP=set(), ENDAT=DUR - 1.3, ENDCARD='THE END?', TITLE='THE GRAVITY BILL', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY, CARDS=[],
        PIX=meter([(w(0), E_(0) + .05, 'g', 0, 0, 1), (w(5), (S_(5) * .38 + E_(5) * .62), 'h', 1400, 30, .62 * (E_(5) - S_(5))), (w(27), w(28) - .02, 'g', 0, 1, .7), (w(28), w(29) - .02, 'g', 1, 4, w(29) - w(28) - .1), (w(29), E_(29) + .3, 'g', 5, 40, E_(29) - S_(29) + .1), (E_(30) + .2, w(31) - .05, 'g', 60, 100, .9)]),
        IMP=[(0, .15, .04), (w(2), .12, .04), (w(3), .10, .04), (w(4), .10, .04), (S_(5) * .38 + E_(5) * .62, .28, .09), (w(7), .0, .03), (w(9), .12, .04), (w(13), .0, .04), (w(14), .12, .04), (w(16), .12, .04), (w(18), .18, .06), (w(20), .10, .03), (w(22), .22, .07), (w(24), .0, .04), (w(30), .15, .05), (w(33) + .5, .18, .06), (w(35) + .5, .08, .04), (w(37) + .4, .15, .05), (w(38) + 1.0, .15, .05), (DUR - 1.3, .20, .0)])
