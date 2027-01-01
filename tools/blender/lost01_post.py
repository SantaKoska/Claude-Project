# LOST AND FOUND, Part 1: cards, word colours and impacts (SER=lost EP=1 python3 tools/blender/shpost.py).
from lost_post import WHO, KEY
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 1', TITLE='LOST AND FOUND', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY,
        CARDS=[('DAY SIX', w(39), E_(39) + .15, 340, 128, C['amber']), ('DAY SEVEN', w(40), E_(40) + .5, 340, 128, C['red'])],
        IMP=[(0, .0, .03), (w(1), .12, .03), (w(2), .20, .05), (w(3), .12, .03), (w(4), .10, .03), (w(5), .10, .03), (w(9), .15, .03), (w(10), .12, .03), (w(11), .12, .03), (w(12), .15, .04), (w(17), .12, .03), (w(20), .15, .04), (w(25), .12, .03), (w(29), .10, .04), (w(34), .0, .05), (w(37), .20, .05), (w(38), .10, .03), (w(40), .15, .05)])
