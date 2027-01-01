# THE GRAVITY BILL, Part 1: cards, word colours and impacts (SER=gravity EP=1 python3 tools/blender/shpost.py).
from gravity_post import WHO, KEY, meter
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(6, 28, 34), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 1', TITLE='THE GRAVITY BILL', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY, CARDS=[],
        PIX=meter([(w(4), E_(4) + .1, 'g', 100, 100, 1), (w(23) + .25, w(24) + .9, 'g', 100, 0, .55), (w(30), w(33) - .05, 'h', 20, 3000, w(33) - w(30) - .1)]),
        IMP=[(0, .0, .03), (w(3) + .34, .12, .05), (w(6), .12, .04), (w(16), .18, .06), (w(18), .0, .03), (w(22), .10, .04), (w(23) + .2, .22, .06), (w(28), .15, .05), ((S_(29) + E_(29)) / 2, .20, .07), (w(33), .15, .04), (w(34), .12, .04), (w(38), .0, .03), (w(40), .0, .03), (DUR - 1.45, .20, .0)])
