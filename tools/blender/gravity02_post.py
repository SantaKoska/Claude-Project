# THE GRAVITY BILL, Part 2: cards, word colours and impacts (SER=gravity EP=2 python3 tools/blender/shpost.py).
from gravity_post import WHO, KEY, meter
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(26,), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 2', TITLE='THE GRAVITY BILL', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY, CARDS=[],
        PIX=meter([(w(1), E_(1) + .2, 'h', 3000, 3000, 1), (w(27), w(29) - .03, 'h', 3000, 120, w(29) - w(27) - .05), (w(33) + .5, w(34) + .6, 'g', 100, 0, .8)]),
        IMP=[(0, .0, .03), (w(4), .0, .03), (w(7), .10, .03), (w(11), .15, .04), (w(15) + .3, .18, .06), (w(19), .12, .04), (w(21), .12, .04), (w(25), .12, .04), (w(26) + .45, .18, .06), (w(28), .12, .05), (w(29), .12, .05), (w(30), .15, .06), (w(33) + 1.2, .22, .07), (w(34), .0, .04), (E_(34) + .1, .15, .05), (DUR - 1.45, .20, .0)])
