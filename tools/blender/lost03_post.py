# LOST AND FOUND, Part 3 (SER=lost EP=3 python3 tools/blender/shpost.py).
from lost_post import WHO, KEY
def config(S_, E_, DUR, C, WHITE):
    w = lambda i: S_(i) - .05
    return dict(SHOUT=(), SKIP=set(), ENDAT=DUR - 1.20, ENDCARD='THE END', TITLE='LOST AND FOUND', BLACK=[], ZOOM=[], WHO=WHO, KEY=KEY,
        CARDS=[],
        IMP=[(0, .0, .03), (w(2), .12, .03), (w(9), .15, .04), (w(10), .15, .05), (w(13), .0, .03), (w(15), .10, .03), (w(17), .0, .04), (w(22), .30, .06), (w(23), .25, .04), (w(26), .0, .03), (w(28), .12, .03), (w(30), .15, .05), (w(34), .0, .03)])
