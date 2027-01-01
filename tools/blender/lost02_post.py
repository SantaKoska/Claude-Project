# LOST AND FOUND, Part 2 (SER=lost EP=2 python3 tools/blender/shpost.py).
from lost_post import WHO, KEY
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(), SKIP=set(), ENDAT=DUR - 1.45, ENDCARD='END OF PART 2', TITLE='LOST AND FOUND', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY,
        CARDS=[('DAY SEVEN', w(0), E_(0) + .1, 340, 128, C['red'])],
        IMP=[(0, .0, .04), (w(2), .12, .03), (w(5), .10, .03), (w(6), .12, .03), (w(10), .0, .04), (w(16), .10, .03), (w(20), .12, .03), (w(24), .10, .03), (w(30), .50, .05), (w(33), .15, .06), (w(34), .25, .06), (w(36), .15, .04), (w(38), .12, .03), (w(40), .0, .04)])
