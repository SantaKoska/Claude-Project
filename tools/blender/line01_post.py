# THE QUEUE, Part 1: cards, word colours and impacts (SER=line EP=1 python3 tools/blender/shpost.py).
from line_post import WHO, KEY, number
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(7, 15, 22, 23), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 1', TITLE='THE QUEUE', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY, CARDS=[],
        PIX=number([(w(2), E_(2) + .2, 1, 1, False), (w(41), E_(41) + .04, 1, 1, False), (w(42), DUR - 1.55, 1, 10000, True)]),
        IMP=[(0, .0, .03), (w(2), .12, .04), (w(7), .15, .05), (w(8), .10, .03), (w(11), .0, .03), (w(15), .15, .04), (w(22), .15, .04), (w(28), .20, .05), (w(29), .0, .03), (w(34), .10, .03), (w(35), .10, .03), (w(36), .10, .03), (w(37), .12, .04), (w(39), .15, .03), (w(41), .12, .04), (w(42), .0, .05)])
